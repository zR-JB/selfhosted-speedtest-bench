cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
export PYSINK=1 FILEB=1024 CHUNK=256
S="base rq@1 rq@10 rq@20 rq@50"
echo "## 100M"; MBIT=100 RTT=20 SECS=6 REPS=2 bash run.sh $S
echo "## loss100"; MBIT=100 RTT=40 LOSS=1% SECS=8 REPS=2 bash run.sh $S
echo "## 1G"; SECS=6 REPS=2 bash run.sh $S
echo "## L300"; MBIT=300 RTT=160 SECS=10 REPS=1 bash run.sh $S
echo "## 10G"; MBIT=10000 RTT=2 OFF=0 SECS=6 REPS=1 bash run.sh $S
