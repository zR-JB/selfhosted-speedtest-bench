#!/bin/bash
# run.sh BIN... ; real server behind a shaped veth path, bare receivers. Needs root.
cd "$(dirname "$0")"; export SRV=${SRV:-1} CLI=${CLI:-2}
unshare -n sleep 3000 & A=$!; unshare -n sleep 3000 & S=$!; unshare -n sleep 3000 & NS3=$!; sleep .3
H="nsenter -t $A -n"; N="nsenter -t $S -n"; M="nsenter -t $NS3 -n"
$H sh -c "ip link set lo up; ip link add va type veth peer name vb netns $S; ip addr add 10.9.1.1/24 dev va; ip link set va up; ip route add default via 10.9.1.2"
$N sh -c "ip link add vc type veth peer name vd netns $NS3; ip addr add 10.9.1.2/24 dev vb; ip addr add 10.9.2.1/24 dev vc; ip link set vb up; ip link set vc up; echo 1 >/proc/sys/net/ipv4/ip_forward"
$M sh -c "ip addr add 10.9.2.2/24 dev vd; ip link set vd up; ip route add default via 10.9.2.1"
if [ "${OFF:-1}" = 1 ]; then ethtool -K x 2>/dev/null; $H ethtool -K va tso off gso off gro off; for d in vb vc; do $N ethtool -K $d tso off gso off gro off; done; $M ethtool -K vd tso off gso off gro off; fi >/dev/null 2>&1
MBIT=${MBIT:-1000}; BURST=$((MBIT * 500)); [ $BURST -lt 16000 ] && BURST=16000; LIM=$((MBIT * 125000)); [ $LIM -gt 2147483647 ] && LIM=2147483647
[ -n "$FIFO" ] && LIM=$((MBIT * 125 * FIFO))
for d in vc vb; do
  $N tc qdisc add dev $d root handle 1: netem delay $((${RTT:-20} * 500))us ${LOSS:+loss $LOSS} limit 1000000
  $N tc qdisc add dev $d parent 1:1 handle 10: tbf rate ${MBIT}mbit burst $BURST limit $LIM
  [ -z "$FIFO" ] && $N tc qdisc add dev $d parent 10:1 handle 20: fq_codel
done
if [ -n "$RPS" ]; then
  r(){ $1 unshare -m sh -c "mount -t sysfs s /sys && echo $3 > /sys/class/net/$2/queues/rx-0/rps_cpus && cat /sys/class/net/$2/queues/rx-0/rps_cpus" || echo RPS failed; }
  r "$H" va $((1 << SRV)); r "$N" vb ${SHP:-8}; r "$N" vc ${SHP:-8}; r "$M" vd 4
fi
rep(){ for v in "--no-children" "--children"; do echo "== $1 $v"; perf report -i /tmp/p.$1 $v -g none --sort sym --comm $2 --stdio 2>/dev/null | grep -v '^#' | grep -v '^$' | head -${TOP:-60}; done; }
for r in $(seq ${REPS:-3}); do for bin in "$@"; do
 if [[ $bin == m,rcv,* ]]; then (sleep .3; exec $M taskset -c $CLI ./m blast 10.9.1.1 5000 $(echo "${SECS:-6.5} + 1" | bc)) & $H taskset -c $SRV ./m rcv ${bin#m,rcv,} 5000 ${SECS:-6.5}; wait $!; continue; fi
 if [[ $bin == m,* ]]; then if [ -n "$PYSINK" ]; then $M taskset -c $CLI python3 -I sink.py & sleep .5; else $M taskset -c $CLI ./m sink 5000 & sleep .2; fi; [ -n "$PERF" ] && { (sleep 2; exec perf record -q -a -C $SRV -g -o /tmp/p.n -F 9999 -- sleep 3 >/dev/null 2>&1) & PP=$!; }; [ -n "$TRACE" ] && (sleep 2; timeout -s INT 3 strace -f -c -p $(pgrep -nf '^./m [^s]') -o /tmp/t.n) >/dev/null 2>&1 & $H taskset -c $SRV ./m ${bin#m,} 10.9.2.2 5000 ${SECS:-6.5}; pkill -f '^\./m sink'; pkill -f sink.py; [ -n "$TRACE" ] && { sleep 1; head -20 /tmp/t.n; }; [ -n "$PERF" ] && { wait $PP; rep n m; }; continue; fi
 label=$bin; [[ $bin == *@* ]] && export K=${bin#*@} KS=${bin#*@} && bin=${bin%@*}
 GM_H1_ADDR=10.9.1.1:7246 $H taskset -c $SRV ../bin/$bin/graphite-meter-server >/dev/null 2>&1 & sleep .8; P=$(pgrep -n graphite-meter)
 [ -n "$TRACE" ] && (sleep 2; timeout -s INT 3 strace -f -c -p $P -o /tmp/t.$bin; sleep .5; P2=$(pgrep -n graphite-meter); timeout -s INT .4 strace -f -ttt -T -p $P2 -o /tmp/u.$bin) >/dev/null 2>&1 &
 if [ -n "$PERF" ]; then (sleep ${PERFD:-0}; exec perf record -q -a -C $SRV -g -o /tmp/p.$bin -F 9999 -- sleep ${PERFS:-1.6} >/dev/null 2>&1) & PP=$!; fi
 [ -n "$TL" ] && python3 -I tl.py $P $TL &
 if [ -n "$TERM" ] && [ "$TERM" != dumb ] && [ -n "$CLIARGS" ]; then
  q(){ awk '{s+=$1} END{print s/1e6}' /proc/$P/task/*/schedstat; }; w(){ grep -h ^voluntary /proc/$P/task/*/status | awk '{s+=$2} END{print s}'; }
  k(){ awk -v c=cpu$SRV '$1==c{print ($2+$3+$4+$7+$8)*10}' /proc/stat; }; ka=$(k); a=$(q); b=$(w); rx=$($H cat /proc/net/dev | awk '/va:/{print $2+$10}'); $M taskset -c ${CPUC:-$CLI,3} ../bin/$bin/graphite-meter-client --url http://10.9.1.1:7246 --report $CLIARGS > /tmp/c.$bin 2>&1
  c=$(q); d=$(w); ry=$($H cat /proc/net/dev | awk '/va:/{print $2+$10}'); echo "CLI $bin core $(echo "$(k)-$ka" | bc) ms [$CLIARGS] $(echo "scale=1; ($c-$a)/(($ry-$rx)/1000000000)" | bc) ms/GB  cpu $(echo "$c-$a" | bc) ms  wakes $((d-b)) | $(grep -E 'Download|Upload' /tmp/c.$bin | head -2 | tr -s ' ' | tr '\n' ' ')"; [ -n "$DBG" ] && cat /tmp/c.$bin
 else $M taskset -c $CLI python3 -I lanes.py ${LANES:-6} ${SECS:-6.5} $P $label; fi; kill $P; sleep .3; [ -n "$TRACE" ] && { sleep 1; head -30 /tmp/t.$bin; head -90 /tmp/u.$bin | cut -c1-170; }
 if [ -n "$PERF" ]; then wait $PP; rep $bin gm-worker-0; fi
done; done
kill $A $S $NS3
