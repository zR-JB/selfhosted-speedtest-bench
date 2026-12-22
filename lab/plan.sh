cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
export PYSINK=1 FILEB=1024 CHUNK=256
B="base new tee kn@1280,128,100,2048 kn@1280,128,100,1280 kn@1024,128,100,2048 kn@768,128,100,1536 kn@1024,64,100,2048 kn@512,64,100,1536"
echo "## 1G"; SECS=6 REPS=2 bash run.sh m,n $B
echo "## 10G"; MBIT=10000 RTT=2 OFF=0 SECS=6 REPS=2 bash run.sh m,n $B
echo "## 100"; MBIT=100 SECS=6 REPS=1 bash run.sh m,n $B
