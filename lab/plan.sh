cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
P="m,n base kn@50,125,8,1,100,1280,128,3072 kn@50,125,8,1,100,1280,192,3072 kn@50,125,8,1,100,1024,128,3072 kn@50,125,8,1,100,768,128,3072 kn@50,125,8,1,200,1024,192,2048 kn@50,125,8,1,400,768,128,2048"
echo "## 1G"; REPS=2 bash run.sh $P
echo "## 10G"; MBIT=10000 RTT=2 OFF=0 REPS=2 bash run.sh $P
echo "## 100M"; MBIT=100 REPS=1 bash run.sh $P
