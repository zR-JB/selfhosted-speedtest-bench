// m blast IP PORT SECS | m rcv POLICY PORT SECS ; policies: e (epoll)  r:LOW_K  a:MS10:MAX_K (low mark lasts tenths of ms at the lane's rate)  T:TICK_MS:LOW_K (all lanes on one tick, low mark as backstop)
// m sink PORT | m POLICY IP PORT SECS ; policies: t:UNSENT_K:TICK_MS  n (nginx)  h:HIGH_K:LOW_K (own lane)  H:HIGH_K:LOW_K (all lanes)  c:HIGH_K:LOW_K:TOTAL_K (own lane, flight counted)  C: same with a pacing cap while flight is high
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <time.h>
#include <fcntl.h>
#include <sys/epoll.h>
#include <sys/socket.h>
#include <sys/sendfile.h>
#include <sys/resource.h>
#include <netinet/in.h>
#include <linux/tcp.h>
#include <arpa/inet.h>
#define L 6
#define B (4u << 20)
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + t.tv_nsec * 1e-9; }
static double cpu(void) { struct timespec t; clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &t); return t.tv_sec + t.tv_nsec * 1e-9; }
static int s[L], fd; static size_t off[L]; static double tot; static long calls;
static long unsent(int i) { struct tcp_info t; socklen_t l = sizeof t; getsockopt(s[i], IPPROTO_TCP, TCP_INFO, &t, &l); return t.tcpi_notsent_bytes; }
static void lowat(int i, unsigned v) { setsockopt(s[i], IPPROTO_TCP, TCP_NOTSENT_LOWAT, &v, 4); }
static int master[2], work[2], teed;
static void prime(void) {
  int u[2]; socketpair(AF_UNIX, SOCK_STREAM, 0, u); pipe(master); pipe(work); fcntl(master[1], F_SETPIPE_SZ, 1 << 20); fcntl(work[1], F_SETPIPE_SZ, 1 << 20); fcntl(work[0], F_SETFL, O_NONBLOCK);
  long TB = getenv("TEEB") ? atol(getenv("TEEB")) << 10 : 256 << 10; int sb = 2 << 20; setsockopt(u[0], SOL_SOCKET, SO_SNDBUF, &sb, 4);
  char *b = malloc(TB); memset(b, 7, TB); long w = 0, got = 0, n = 0;
  while (got < TB) {
    if (w < TB) { ssize_t r = send(u[0], b + w, TB - w > 36544 ? 36544 : TB - w, MSG_DONTWAIT); if (r > 0) w += r; }
    if (got < w) { ssize_t r = splice(u[1], 0, master[1], 0, w - got, SPLICE_F_NONBLOCK); if (r <= 0) break; got += r; n++; }
  }
  fprintf(stderr, "master %ld bytes, %ld splices\n", got, n);
}
static long fillt(int i, long want) {
  long done = 0; static long have;
  while (want > 0) {
    if (!have) { ssize_t t = tee(master[0], work[1], 1 << 30, SPLICE_F_NONBLOCK); calls++; if (t <= 0) { perror("tee"); exit(9); } have = t; }
    ssize_t r = splice(work[0], 0, s[i], 0, have < want ? have : want, SPLICE_F_NONBLOCK); calls++;
    if (r <= 0) break;
    have -= r; want -= r; tot += r; done += r;
  }
  return done;
}
static long fill(int i, long want) {
  if (teed) return fillt(i, want);
  long done = 0;
  while (want > 0) {
    size_t n = B - off[i] < (size_t)want ? B - off[i] : (size_t)want; off_t o = off[i];
    ssize_t r = sendfile(s[i], fd, &o, n); calls++;
    if (r <= 0) break;
    off[i] = (off[i] + r) % B; want -= r; tot += r; done += r;
  }
  return done;
}
static void cap(int i, long high, long low, long total, int pace) {
  struct tcp_info t; socklen_t l = sizeof t; getsockopt(s[i], IPPROTO_TCP, TCP_INFO, &t, &l);
  long flight = (long)t.tcpi_unacked * t.tcpi_snd_mss, h = total - flight;
  h = h > high ? high : h < low * 3 / 2 ? low * 3 / 2 : h;
  if (pace) {
    static unsigned long was[L]; unsigned long r = ~0ul - 1; double bdp = (double)t.tcpi_delivery_rate * t.tcpi_min_rtt * 1e-6;
    if (t.tcpi_delivery_rate > (2 << 20) && flight > bdp * 1.5 && flight > 384 << 10) r = t.tcpi_delivery_rate * 0.8;
    if (r != was[i]) { setsockopt(s[i], SOL_SOCKET, SO_MAX_PACING_RATE, &r, 8); was[i] = r; }
  }
  lowat(i, h); fill(i, 1l << 40); lowat(i, low);
}
// F: D plus a pacing cap while the opening shows a standing queue; the first loss or two seconds end it.
static double born; static char paced[L];
static void final(int i, long high, long low, long total) {
  struct tcp_info t; socklen_t l = sizeof t; getsockopt(s[i], IPPROTO_TCP, TCP_INFO, &t, &l);
  long flight = (long)t.tcpi_unacked * t.tcpi_snd_mss, floor = flight / 4 > low * 3 / 2 ? flight / 4 : low * 3 / 2, h = total - flight;
  double bdp = (double)t.tcpi_delivery_rate * t.tcpi_min_rtt * 1e-6; unsigned long r = ~0ul - 1;
  int over = total != 1401 << 10 && now() - born < 2 && !t.tcpi_total_retrans && flight > 384 << 10 && flight > 1.5 * bdp && t.tcpi_rtt > t.tcpi_min_rtt + t.tcpi_min_rtt / 5 + 1000;
  if (over) r = t.tcpi_delivery_rate * 0.8;
  if (over || paced[i]) setsockopt(s[i], SOL_SOCKET, SO_MAX_PACING_RATE, &r, 8);
  paced[i] = over;
  h = h < floor ? floor : h; h = h > high ? high : h;
  lowat(i, h); fill(i, 1l << 40); lowat(i, low);
}
// G:HIGH_MS10:LOW_MS10:PACE_PCT : F's marks as floors, scaled so they last tenths of milliseconds at the lane's rate.
static void scaled(int i, long hms, long lms, long pct) {
  struct tcp_info t; socklen_t l = sizeof t; getsockopt(s[i], IPPROTO_TCP, TCP_INFO, &t, &l);
  double rate = t.tcpi_delivery_rate, bdp = rate * t.tcpi_min_rtt * 1e-6;
  long flight = (long)t.tcpi_unacked * t.tcpi_snd_mss, low = rate * lms * 1e-4, high = rate * hms * 1e-4;
  low = low < 128 << 10 ? 128 << 10 : low > 1 << 20 ? 1 << 20 : low; high = high < 1 << 20 ? 1 << 20 : high > 4 << 20 ? 4 << 20 : high;
  long floor = high > 1 << 20 ? high : flight / 4 > low * 3 / 2 ? flight / 4 : low * 3 / 2, h = (1400 << 10) - flight; unsigned long r = ~0ul - 1;
  int over = now() - born < 2 && !t.tcpi_total_retrans && flight > 384 << 10 && flight > 1.5 * bdp && t.tcpi_rtt > t.tcpi_min_rtt + t.tcpi_min_rtt / 5 + 1000;
  if (over) r = rate * pct / 100;
  if (over || paced[i]) setsockopt(s[i], SOL_SOCKET, SO_MAX_PACING_RATE, &r, 8);
  paced[i] = over;
  h = h < floor ? floor : h; h = h > high ? high : h;
  lowat(i, h); fill(i, 1l << 40); lowat(i, low);
}
// X:HIGH_K:HIGH_MS10:LOW_K : refill lasts tenths of ms at the lane's rate but at least HIGH, less any flight beyond the path's BDP.
static void excess(int i, long high, long ms10, long low) {
  struct tcp_info t; socklen_t l = sizeof t; getsockopt(s[i], IPPROTO_TCP, TCP_INFO, &t, &l);
  double rate = t.tcpi_delivery_rate, bdp = rate * t.tcpi_min_rtt * 1e-6; long flight = (long)t.tcpi_unacked * t.tcpi_snd_mss, h = rate * ms10 * 1e-4; unsigned long r = ~0ul - 1;
  int over = now() - born < 2 && !t.tcpi_total_retrans && flight > 384 << 10 && flight > 1.5 * bdp && t.tcpi_rtt > t.tcpi_min_rtt + t.tcpi_min_rtt / 5 + 1000;
  if (over) r = rate * 0.8;
  if (over || paced[i]) setsockopt(s[i], SOL_SOCKET, SO_MAX_PACING_RATE, &r, 8);
  paced[i] = over;
  h = h < high ? high : h > 2 * high ? 2 * high : h;
  if (flight > bdp * 1.25) h -= flight - bdp * 1.25;
  if (h < low * 3 / 2) h = low * 3 / 2;
  lowat(i, h); fill(i, 1l << 40); lowat(i, low);
}
// Y:HIGH_K:HIGH_MS10:LOW_K:FLOOR_MS10 : X with a refill floor that also lasts at the lane's rate.
static long floor10;
static void lasting(int i, long high, long ms10, long low) {
  struct tcp_info t; socklen_t l = sizeof t; getsockopt(s[i], IPPROTO_TCP, TCP_INFO, &t, &l);
  double rate = t.tcpi_delivery_rate, bdp = rate * t.tcpi_min_rtt * 1e-6; long flight = (long)t.tcpi_unacked * t.tcpi_snd_mss, h = rate * ms10 * 1e-4, least = rate * floor10 * 1e-4; unsigned long r = ~0ul - 1;
  int over = now() - born < 2 && !t.tcpi_total_retrans && flight > 384 << 10 && flight > 1.5 * bdp && t.tcpi_rtt > t.tcpi_min_rtt + t.tcpi_min_rtt / 5 + 1000;
  if (over) r = rate * 0.8;
  if (over || paced[i]) setsockopt(s[i], SOL_SOCKET, SO_MAX_PACING_RATE, &r, 8);
  paced[i] = over;
  h = h < high ? high : h > 3 << 20 ? 3 << 20 : h;
  if (least < low * 3 / 2) least = low * 3 / 2;
  if (least > h) least = h;
  if (flight > bdp * 1.25) h -= flight - bdp * 1.25;
  if (h < least) h = least;
  lowat(i, h); fill(i, 1l << 40); lowat(i, low);
}
static double due[L];
// D: refill to total-flight, never below flight/4. S: also hold supply while flight exceeds 3 BDP (and 1 MiB).
static void supply(int i, long high, long low, long total, int hold) {
  struct tcp_info t; socklen_t l = sizeof t; getsockopt(s[i], IPPROTO_TCP, TCP_INFO, &t, &l);
  long flight = (long)t.tcpi_unacked * t.tcpi_snd_mss, floor = flight / 4 > low * 3 / 2 ? flight / 4 : low * 3 / 2, h = total - flight;
  double bdp = (double)t.tcpi_delivery_rate * t.tcpi_min_rtt * 1e-6;
  due[i] = 0;
  if (hold && flight > 1 << 20 && flight > hold * bdp) { due[i] = now() + t.tcpi_min_rtt * 0.25e-6 + 1e-3; return; }
  h = h < floor ? floor : h; h = h > high ? high : h;
  lowat(i, h); fill(i, 1l << 40); lowat(i, low);
}
static int blast(char **v) {
  int k[L]; static char b[1 << 20]; double t0 = now(); int ep = epoll_create1(0);
  for (int i = 0; i < L; i++) {
    struct sockaddr_in a = {AF_INET, htons(atoi(v[3])), {inet_addr(v[2])}}; k[i] = socket(AF_INET, SOCK_STREAM, 0);
    if (connect(k[i], (void *)&a, sizeof a)) { perror("connect"); return 1; }
    fcntl(k[i], F_SETFL, O_NONBLOCK); unsigned lw = 512 << 10; setsockopt(k[i], IPPROTO_TCP, TCP_NOTSENT_LOWAT, &lw, 4);
    struct epoll_event e = {EPOLLOUT, {.u32 = i}}; epoll_ctl(ep, EPOLL_CTL_ADD, k[i], &e);
  }
  while (now() - t0 < atof(v[4])) { struct epoll_event e[L]; int n = epoll_wait(ep, e, L, 100); for (int j = 0; j < n; j++) while (send(k[e[j].data.u32], b, sizeof b, MSG_NOSIGNAL) > 0); }
  return 0;
}
static int rcv(char **v) {
  char p = v[2][0]; long x = 0, y = 0; sscanf(v[2] + 1, ":%ld:%ld", &x, &y); double T = atof(v[4]);
  int l = socket(AF_INET, SOCK_STREAM, 0), o = 1, k[L], ep = epoll_create1(0); long mark[L]; double at[L], seen[L]; long acc[L]; static char b[2 << 20];
  setsockopt(l, SOL_SOCKET, SO_REUSEADDR, &o, 4); struct sockaddr_in a = {AF_INET, htons(atoi(v[3])), {0}}; if (bind(l, (void *)&a, sizeof a)) return 1; listen(l, 9);
  for (int i = 0; i < L; i++) { k[i] = accept(l, 0, 0); fcntl(k[i], F_SETFL, O_NONBLOCK); struct epoll_event e = {EPOLLIN | EPOLLET, {.u32 = i}}; epoll_ctl(ep, EPOLL_CTL_ADD, k[i], &e); at[i] = seen[i] = now(); acc[i] = 0; mark[i] = 1; if (p == 'r' || p == 'T') { int m = (p == 'T' ? y : x) << 10; setsockopt(k[i], SOL_SOCKET, SO_RCVLOWAT, &m, 4); mark[i] = m; } }
  double t0 = now(), c0 = cpu(), c1 = 0, t1 = 0, g1 = 0, tl = 0; long wakes = 0, w1 = 0; unsigned pk = 0, pks = 0;
  while (now() - t0 < T) {
    if (!t1 && now() - t0 > 1.5) { c1 = cpu(); g1 = tot; t1 = now(); w1 = wakes; pks = 0; }
    double gone = (now() - t0) * 1e3; int left = p == 'T' ? (int)(x - gone + (long)(gone / x) * x) + 1 : 25;
    struct epoll_event e[L]; int n = epoll_wait(ep, e, L, left), hit[L] = {0}; wakes++; double t = now();
    for (int j = 0; j < n; j++) hit[e[j].data.u32] = 1;
    for (int i = 0; i < L; i++) {
      if (!hit[i] && (p == 'T' ? n > 0 : t - seen[i] < .025)) continue;
      seen[i] = t; ssize_t r; while ((r = recv(k[i], b, sizeof b, MSG_TRUNC)) > 0) { acc[i] += r; tot += r; calls++; if (r < 32768) break; }
      if (p == 'a' && t - at[i] >= .02) {
        long m = acc[i] / (t - at[i]) * x * 1e-4; m = m > y << 10 ? y << 10 : m < 8 << 10 ? 1 : m; at[i] = t; acc[i] = 0;
        if (labs(m - mark[i]) > mark[i] / 4) { int q = m; setsockopt(k[i], SOL_SOCKET, SO_RCVLOWAT, &q, 4); mark[i] = m; }
      }
    }
    if (t - tl > .03) { tl = t; unsigned q = 0; for (int i = 0; i < L; i++) { unsigned m[9]; socklen_t z = sizeof m; getsockopt(k[i], SOL_SOCKET, 55, m, &z); q += m[0] + m[4]; } if (q > pk) pk = q; if (q > pks) pks = q; }
  }
  double g = (tot - g1) / 1e9, dt = now() - t1;
  printf("m rcv,%-9s open %4.0f MB %5.1f ms | steady %5.0f Mbit/s %5.1f ms/GB wakes/s %4.0f KB/call %4.0f | all %5.1f ms/GB | sock %4.1f steady %4.1f MB\n", v[2], g1 / 1e6, 1e3 * (c1 - c0), g * 8e3 / dt, 1e3 * (cpu() - c1) / g, (wakes - w1) / dt, tot / 1e3 / calls, 1e3 * (cpu() - c0) / (tot / 1e9), pk / 1e6, pks / 1e6);
  return 0;
}
int main(int c, char **v) {
  if (!strcmp(v[1], "blast")) return blast(v);
  if (!strcmp(v[1], "rcv")) return rcv(v);
  if (!strcmp(v[1], "sink")) {
    int l = socket(AF_INET, SOCK_STREAM, 0), o = 1; setsockopt(l, SOL_SOCKET, SO_REUSEADDR, &o, 4);
    struct sockaddr_in a = {AF_INET, htons(atoi(v[2])), {0}}; if (bind(l, (void *)&a, sizeof a)) return 1; listen(l, 9);
    for (;;) { int k = accept(l, 0, 0); if (!fork()) { static char b[1 << 20]; while (recv(k, b, sizeof b, MSG_TRUNC) > 0); _exit(0); } close(k); }
  }
  char p = v[1][0]; long x = 0, y = 0, z = 0; sscanf(v[1] + 1, ":%ld:%ld:%ld:%ld", &x, &y, &z, &floor10); double T = atof(v[4]);
  fd = open("/var/tmp", O_TMPFILE | O_RDWR, 0600); char *b = malloc(B); memset(b, 7, B); if (write(fd, b, B) != B) return 2; free(b);
  if ((teed = !!getenv("TEE"))) prime();
  int ep = epoll_create1(0);
  double c0 = cpu(), t0 = now(); born = t0;
  for (int i = 0; i < L; i++) {
    struct sockaddr_in a = {AF_INET, htons(atoi(v[3])), {inet_addr(v[2])}}; s[i] = socket(AF_INET, SOCK_STREAM, 0);
    if (connect(s[i], (void *)&a, sizeof a)) { perror("connect"); return 1; }
    fcntl(s[i], F_SETFL, O_NONBLOCK);
    if (p != 'n' && p != 'N') { unsigned long r = ~0ul - 1; setsockopt(s[i], SOL_SOCKET, SO_MAX_PACING_RATE, &r, 8); }
    if (p != 't') { struct epoll_event e = {EPOLLOUT | EPOLLET, {.u32 = i}}; epoll_ctl(ep, EPOLL_CTL_ADD, s[i], &e); }
  }
  double c1 = 0, g1 = 0, t1 = 0, tn = now(), tl = 0; long w1 = 0, wakes = 0; unsigned pk = 0, pks = 0;
  while (now() - t0 < T) {
    if (!t1 && now() - t0 > 1.5) { c1 = cpu(); g1 = tot; t1 = now(); w1 = wakes; }
    if (p == 't') {
      for (int i = 0; i < L; i++) { long w = x * 1024 - unsent(i); if (w > 65536) fill(i, w); }
      tn += y * 1e-3; double d = tn - now(); if (d > 0) usleep(d * 1e6); else tn = now();
    } else {
      struct epoll_event e[L]; double nd = 1e18; for (int i = 0; i < L; i++) if (due[i] && due[i] < nd) nd = due[i];
      int to = nd > 1e17 ? 100 : nd <= now() ? 0 : (int)((nd - now()) * 1e3) + 1;
      int k = epoll_wait(ep, e, L, to);
      for (int i = 0; i < L; i++) if (due[i] && due[i] <= now()) supply(i, x << 10, y << 10, z << 10, p == 'S' ? 3 : 2);
      for (int j = 0; j < k; j++) if (p == 'H') { for (int i = 0; i < L; i++) { lowat(i, x << 10); fill(i, 1l << 40); lowat(i, y << 10); } break; }
        else if (p == 'X') excess(e[j].data.u32, x << 10, y, z << 10);
        else if (p == 'Y') lasting(e[j].data.u32, x << 10, y, z << 10);
        else if (p == 'G') scaled(e[j].data.u32, x, y, z);
        else if (p == 'F' || p == 'N') final(e[j].data.u32, x << 10, y << 10, z << 10);
        else if (p == 'D' || p == 'S' || p == 'T') supply(e[j].data.u32, x << 10, y << 10, z << 10, p == 'D' ? 0 : p == 'S' ? 3 : 2);
        else if (p == 'c' || p == 'C') cap(e[j].data.u32, x << 10, y << 10, (z << 10) / L, p == 'C');
        else { int i = e[j].data.u32; if (p == 'h') lowat(i, x << 10); fill(i, 1l << 40); if (p == 'h') lowat(i, y << 10); }
    }
    wakes++;
    if (now() - tl > .05) { tl = now(); unsigned q = 0; for (int i = 0; i < L; i++) { unsigned m[9]; socklen_t l = sizeof m; getsockopt(s[i], SOL_SOCKET, 55, m, &l); q += m[5]; } if (q > pk) pk = q; if (t1 && q > pks) pks = q; }
  }
  double g = (tot - g1) / 1e9, dt = now() - t1;
  printf("m %-14s open %4.0f MB %5.1f ms | steady %5.0f Mbit/s %5.1f ms/GB wakes/s %4.0f KB/call %4.0f | all %5.1f ms/GB | sock %4.1f steady %4.1f MB\n", v[1], g1 / 1e6, 1e3 * (c1 - c0), g * 8e3 / dt, 1e3 * (cpu() - c1) / g, (wakes - w1) / dt, tot / 1e3 / calls, 1e3 * (cpu() - c0) / (tot / 1e9), pk / 1e6, pks / 1e6);
}
