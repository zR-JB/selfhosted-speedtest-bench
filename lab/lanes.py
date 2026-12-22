import json,socket,sys,time,threading,glob,re,subprocess,os
n=int(sys.argv[1]);T=float(sys.argv[2]);pid=sys.argv[3];UP=os.environ.get('DIR')=='up'
def cpu():
    t=0
    for f in glob.glob(f'/proc/{pid}/task/*/schedstat'):
        try:t+=int(open(f).read().split()[0])
        except OSError:pass
    return t/1e9
def sw():
    v=0
    for f in glob.glob(f'/proc/{pid}/task/*/status'):
        try:v+=int(re.search(r'\nvoluntary_ctxt_switches:\s+(\d+)',open(f).read())[1])
        except OSError:pass
    return v
def core():
    f=[l for l in open('/proc/stat') if l.startswith('cpu%s '%os.environ.get("SRV","5"))][0].split();return sum(map(int,f[1:4]))/100+(int(f[6])+int(f[7]))/100
HOST='10.9.1.1'
TICK=float(os.environ.get('TICK') or 0)/1e3;got=[0]*n;stop=False;peak=[0,0.];blob=os.urandom(1<<20)
def lease():
    s=socket.create_connection((HOST,7246));q=b'{"measurements":16,"sessions":0,"uploads":1}'
    s.sendall(b'POST /lease HTTP/1.1\r\nHost: 10.9.1.1:7246\r\nConnection: close\r\nContent-Type: application/json\r\nContent-Length: %d\r\n\r\n'%len(q)+q)
    a=b''
    while (r:=s.recv(65536)): a+=r
    a=json.loads(a[a.index(b'\r\n\r\n')+4:]);return a['token'],a['uploads'][0]
def lane(i):
    s=socket.create_connection((HOST,7246));t='GET /download?bytes=4000000000' if not UP else 'POST /upload?id='+UID
    s.sendall(f'{t}&lane={i} HTTP/1.1\r\nHost: 10.9.1.1:7246\r\nAccept: */*\r\n{"Content-Length: 4000000000"+CR+"Graphite-Meter-Lease: "+TOK+CR if UP else ""}\r\n'.encode())
    LW=int(os.environ.get('LOWAT') or 0)
    if LW: s.setsockopt(socket.SOL_SOCKET,socket.SO_RCVLOWAT,LW)
    b=bytearray(4<<20);FL=socket.MSG_TRUNC if TICK else 0;first=1
    try:
        while not stop:
            if TICK and not first: time.sleep(TICK-time.monotonic()%TICK)
            r=s.send(blob) if UP else s.recv_into(b,4<<20,FL if not first else 0)
            if first and not UP:
                first=0
                if b'200' not in bytes(b[:20]): print(bytes(b[:300]))
            if not r:break
            if not UP: got[i]+=r
    except OSError as e: print(e)
    if UP: s.setsockopt(socket.SOL_SOCKET,socket.SO_LINGER,b'\1\0\0\0\0\0\0\0')
    s.close()
def mem():
    while not stop:
        o=subprocess.run(['nsenter','-t',pid,'-n','ss','-tmnHi','sport = 7246'],capture_output=True,text=True).stdout
        m=sum(int(a) for a in re.findall(r'skmem:\(r(\d+)',o))+sum(int(a)+int(b) for a,b in re.findall(r',f(\d+),w(\d+)',o))
        if UP:
            for i,x in enumerate(re.findall(r'bytes_received:(\d+)',o)[:n]): got[i]=int(x)
        if m>peak[0]: peak[:]=[m,time.time()-t0]
        time.sleep(.03)
CR=chr(13)+chr(10)
TOK,UID=lease() if UP else ('','')
c0=cpu();k0=core();t0=time.time()
ts=[threading.Thread(target=lane,args=(i,)) for i in range(n)]+[threading.Thread(target=mem)];[t.start() for t in ts]
time.sleep(1.5);c1=cpu();k1=core();s1=sw();g1=sum(got);t1=time.time();time.sleep(T-1.5)
c2=cpu();k2=core();s2=sw();g2=sum(got);t2=time.time();stop=True;[t.join(5) for t in ts]
gb=(g2-g1)/1e9
print(f"{sys.argv[4]:26} {'up' if UP else 'dn'} open {g1/1e6:4.0f} MB {1e3*(c1-c0):5.1f} ms | steady {gb*8e3/(t2-t1):5.0f} Mbit/s {1e3*(c2-c1)/gb:6.1f} ms/GB core {1e3*(k2-k1)/gb:5.0f} sw/s {(s2-s1)/(t2-t1):5.0f} | all {1e3*(c2-c0)/(g2/1e9):6.1f} ms/GB | sock {peak[0]/1e6:4.1f} MB @{peak[1]:.1f}s",flush=True)
os._exit(0)
