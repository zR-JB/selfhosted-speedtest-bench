cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
export PYSINK=1 FILEB=1024 CHUNK=256
A=1280,128,100,3072,192,1,1; B=1280,128,400,1280,192,1,1
S="base tee kn@$A,1,90,125,384 kn@$A,1,75,125,384 kn@$A,1,95,110,384 kn@$B,1,90,125,384 kn@$B,1,80,150,384"
echo "## 10G"; MBIT=10000 RTT=2 OFF=0 SECS=6 REPS=2 bash run.sh $S
echo "## L300"; MBIT=300 RTT=160 SECS=11 REPS=2 bash run.sh $S
echo "## L1000"; MBIT=1000 RTT=100 SECS=8 REPS=2 bash run.sh $S
echo "## 1G"; SECS=6 REPS=1 bash run.sh $S
echo "## bloat"; MBIT=300 RTT=20 FIFO=200 SECS=8 REPS=1 bash run.sh $S
export DIR=up
R="base tee kn@:16,1024,1 kn@:4,1024"
echo "## loss100up"; MBIT=100 RTT=40 LOSS=1% SECS=11 REPS=2 bash run.sh $R
echo "## 1Gup"; SECS=6 REPS=1 bash run.sh $R
echo "## 10Gup"; MBIT=10000 RTT=2 OFF=0 SECS=6 REPS=2 bash run.sh $R
