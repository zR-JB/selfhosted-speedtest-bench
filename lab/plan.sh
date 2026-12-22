cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
sysctl net.ipv4.tcp_congestion_control
export PYSINK=1 FILEB=1024 CHUNK=256
echo "## 1G"; REPS=2 bash run.sh m,n; echo "## 1G tee"; TEE=1 REPS=2 bash run.sh m,n; echo "## 1G tee2M"; TEE=1 TEEB=2048 REPS=2 bash run.sh m,n
echo "## 1G"; REPS=2 bash run.sh base new kn@1280,125,1000,75,100,5
export MBIT=10000 RTT=2 OFF=0
echo "## 10G"; REPS=2 bash run.sh m,n;  echo "## 10G tee"; TEE=1 REPS=2 bash run.sh m,n
echo "## 10G"; REPS=2 bash run.sh base new kn@1792,125,1000,75,150,5 kn@1792,100,1000,50,150,5 kn@1536,100,1000,50,150,5 kn@1280,100,1000,50,150,5 kn@1536,100,500,50,150,5
export -n MBIT RTT OFF; unset MBIT RTT OFF
echo "## perf"; TOP=70 PERF=1 PERFD=2 PERFS=4 REPS=1 bash run.sh m,n; echo "## perf tee"; TEE=1 TOP=70 PERF=1 PERFD=2 PERFS=4 REPS=1 bash run.sh m,n
