import sys,time,re,subprocess,glob
pid=sys.argv[1];T=float(sys.argv[2]);S=.15
def q():
    c=w=0
    for f in glob.glob(f'/proc/{pid}/task/*/schedstat'): c+=int(open(f).read().split()[0])
    for f in glob.glob(f'/proc/{pid}/task/*/status'): w+=int(re.search(r'\nvoluntary_ctxt_switches:\s+(\d+)',open(f).read())[1])
    return c/1e6,w
def pk():
    o=subprocess.run(['nsenter','-t',pid,'-n','cat','/proc/net/dev'],capture_output=True,text=True).stdout
    f=re.search(r'va:(.*)',o)[1].split();return int(f[1]),int(f[9])
def si():
    f=[l for l in open('/proc/stat') if l.startswith('cpu1 ')][0].split();return sum(map(int,f[6:8]))*10,sum(map(int,f[1:4]))*10
t0=time.time();p=q();r0=0;s0=si();b0=0;k0=pk()
while time.time()-t0<T:
    time.sleep(S);n=q();s=si();k=pk()
    o=subprocess.run(['nsenter','-t',pid,'-n','ss','-tnHi','sport = 7246'],capture_output=True,text=True).stdout
    g=lambda x:[float(v) for v in re.findall(x,o)]
    r=sum(g(r'retrans:\d+/(\d+)'));b=sum(g(r'bytes_acked:(\d+)'))
    print(f"TL {time.time()-t0:5.2f} cpu {n[0]-p[0]:6.1f} ms wakes {n[1]-p[1]:4d} softirq {s[0]-s0[0]:4d} task {s[1]-s0[1]:4d} | conns {o.count('cubic'):2d} rtt {max(g(r' rtt:([\d.]+)') or [0]):6.1f} unack {sum(g(r'unacked:(\d+)')):6.0f} retr+ {r-r0:5.0f} acked {(b-b0)/1e6:6.1f} MB tx {k[1]-k0[1]:6d} rx {k[0]-k0[0]:5d} cwnd {sum(g(r' cwnd:(\d+)')):6.0f} pace {sum(g(r'pacing_rate ([\d.]+)bps'))/1e6:7.0f} notsent {sum(g(r'notsent:(\d+)'))/1e6:5.2f}",flush=True)
    p,r0,s0,b0,k0=n,r,s,b,k
