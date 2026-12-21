#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <time.h>
#include <poll.h>
#include <linux/sock_diag.h>
#include <sys/epoll.h>
#include <errno.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/socket.h>
#include <sys/sendfile.h>
#include <sys/resource.h>
#include <netinet/in.h>
#include <netinet/tcp.h>
#include <arpa/inet.h>
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;}
static double cpu(){struct rusage r;getrusage(RUSAGE_SELF,&r);return r.ru_utime.tv_sec+r.ru_stime.tv_sec+(r.ru_utime.tv_usec+r.ru_stime.tv_usec)*1e-6;}
int main(int c,char**v){ // m sink port | m MODE ip port chunkKB paceMS seconds
 if(!strcmp(v[1],"sink")){int s=socket(AF_INET,SOCK_STREAM,0),o=1;setsockopt(s,SOL_SOCKET,SO_REUSEADDR,&o,4);struct sockaddr_in a={AF_INET,htons(atoi(v[2])),{0}};bind(s,(void*)&a,sizeof a);listen(s,9);for(;;){int k=accept(s,0,0);if(!fork()){static char b[1<<20];while(recv(k,b,sizeof b,MSG_TRUNC)>0);_exit(0);}close(k);}}
 char*mode=v[1];int L=6;size_t chunk=atoi(v[4])*1024;double pace=atof(v[5])*1e-3,T=atof(v[6]);
 size_t B=2<<20;int fd=-1;char*p=0;
 if(strstr(mode,"tmp")){fd=open("/var/tmp",O_TMPFILE|O_RDWR,0600);}
 else if(strstr(mode,"memfd"))fd=memfd_create("x",0);
 else if(strstr(mode,"shmhuge")){fd=memfd_create("x",0);ftruncate(fd,B);p=mmap(0,B,PROT_READ|PROT_WRITE,MAP_SHARED,fd,0);printf("adv %d ",madvise(p,B,MADV_HUGEPAGE));memset(p,1,B);printf("coll %d ",madvise(p,B,25));}
 if(fd>=0&&!p){char*b=malloc(B);memset(b,7,B);write(fd,b,B);free(b);}
 if(fd<0){char*m=mmap(0,2*B,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);p=(char*)(((size_t)m+B-1)&~(B-1));madvise(p,B,strstr(mode,"4k")?MADV_NOHUGEPAGE:MADV_HUGEPAGE);memset(p,7,B);}
 int zc=!strncmp(mode,"zc",2),cp=!strncmp(mode,"copy",4);int s[16];size_t off[16]={0};
 for(int i=0;i<L;i++){s[i]=socket(AF_INET,SOCK_STREAM,0);struct sockaddr_in a={AF_INET,htons(atoi(v[3])),{inet_addr(v[2])}};if(connect(s[i],(void*)&a,sizeof a)){perror("conn");return 1;}int o=1;if(zc)setsockopt(s[i],SOL_SOCKET,SO_ZEROCOPY,&o,4);unsigned long r=~0ul-1;setsockopt(s[i],SOL_SOCKET,SO_MAX_PACING_RATE,&r,8);}

 if(!strncmp(mode,"ep",2)||!strncmp(mode,"nginx",5)){int ep=epoll_create1(0);unsigned lw=chunk;if(fd<0)return 2;
  for(int i=0;i<L;i++){fcntl(s[i],F_SETFL,O_NONBLOCK);if(mode[0]=='e')setsockopt(s[i],IPPROTO_TCP,TCP_NOTSENT_LOWAT,&lw,4);struct epoll_event e={EPOLLOUT|EPOLLET,{.u32=i}};epoll_ctl(ep,EPOLL_CTL_ADD,s[i],&e);}
  double t0=now(),c0=0,b0=0,tot=0;long calls=0,wk=0;int warm=0;unsigned mx=0;double tl=0;
  while(now()-t0<T){if(!warm&&now()-t0>1.5){warm=1;c0=cpu();b0=tot;calls=wk=0;}
   struct epoll_event e[16];int k=epoll_wait(ep,e,16,100);wk++;
   for(int j=0;j<k;j++){int i=e[j].data.u32;for(;;){off_t o=off[i];ssize_t r=sendfile(s[i],fd,&o,B-off[i]);calls++;if(r<=0)break;off[i]=(off[i]+r)%B;tot+=r;}}
   if(now()-tl>.05){tl=now();unsigned q=0;for(int i=0;i<L;i++){unsigned m[9];socklen_t l=sizeof m;getsockopt(s[i],SOL_SOCKET,55,m,&l);q+=m[5];}if(q>mx)mx=q;}}
  double gb=(tot-b0)/1e9;printf("%-6s lw %4uK %5.0f Mbit/s  cpu %6.1f ms/GB  %5.0f KB/call %5.0f wakes/s  peak wmem %.1f MB\n",mode,lw>>10,gb*8e3/(now()-t0-1.5),(cpu()-c0)/gb*1e3,gb*1e6/calls,wk/(now()-t0-1.5),mx/1e6);return 0;}
 double t0=now(),st=0,c0=0,b0=0;double tot=0,calls=0,nob=0;double tn=t0;int warm=0;
 while(now()-t0<T){ if(!warm&&now()-t0>1.5){warm=1;c0=cpu();b0=tot;st=0;calls=0;}
  for(int i=0;i<L;i++){struct tcp_info ti;socklen_t l=sizeof ti;getsockopt(s[i],IPPROTO_TCP,TCP_INFO,&ti,&l);long want=(long)chunk-ti.tcpi_notsent_bytes;
   while(want>=65536){size_t n=want<B-off[i]?want:B-off[i];double a=now();ssize_t r;
    if(zc)r=send(s[i],p+off[i],n,MSG_ZEROCOPY|MSG_DONTWAIT);else if(cp)r=send(s[i],p+off[i],n,MSG_DONTWAIT);else{off_t o=off[i];int fl=fcntl(s[i],F_GETFL);if(!(fl&O_NONBLOCK))fcntl(s[i],F_SETFL,fl|O_NONBLOCK);r=sendfile(s[i],fd,&o,n);}
    st+=now()-a;calls++;if(r<=0){if(errno==ENOBUFS)nob++;break;}off[i]=(off[i]+r)%B;want-=r;tot+=r;}}
  tn+=pace;double d=tn-now();if(d>0)usleep(d*1e6);else tn=now();}
 double gb=(tot-b0)/1e9;printf("%-12s %5.0f Mbit/s  cpu %6.1f ms/GB  in-send %6.1f ms/GB  %5.0f KB/call nobufs %g\n",mode,gb*8e3/(now()-t0-1.5),(cpu()-c0)/gb*1e3,st/gb*1e3,gb*1e6/calls,nob);}
