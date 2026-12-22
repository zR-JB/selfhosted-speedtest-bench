cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
export PYSINK=1 FILEB=1024 CHUNK=256
P=1,1,1,95,110,384
S="base kn@1280,128,100,3072,192,$P kn@1280,128,200,2048,192,$P kn@960,128,400,960,192,$P kn@768,128,400,1024,128,$P kn@640,96,800,640,128,$P kn@512,96,800,512,96,$P kn@384,64,800,512,64,$P"
echo "## 10G"; MBIT=10000 RTT=2 OFF=0 SECS=6 REPS=2 bash run.sh $S
echo "## 1G"; SECS=6 REPS=2 bash run.sh $S
echo "## L1000"; MBIT=1000 RTT=100 SECS=8 REPS=1 bash run.sh $S
echo "## L300"; MBIT=300 RTT=160 SECS=11 REPS=1 bash run.sh $S
echo "## 100M"; MBIT=100 RTT=10 SECS=6 REPS=1 bash run.sh $S
