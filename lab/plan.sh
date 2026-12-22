cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
export PYSINK=1 FILEB=1024 CHUNK=256 DIR=up
S="base tick slow"
echo "## loss100up"; MBIT=100 RTT=40 LOSS=1% SECS=11 REPS=6 bash run.sh $S
echo "## loss1000up"; MBIT=1000 RTT=40 LOSS=0.1% SECS=8 REPS=3 bash run.sh $S
echo "## 100Mup"; MBIT=100 RTT=20 SECS=5 REPS=1 bash run.sh $S
echo "## L300up"; MBIT=300 RTT=160 SECS=10 REPS=1 bash run.sh $S
echo "## 1Gup"; SECS=5 REPS=1 bash run.sh $S
echo "## 10Gup"; MBIT=10000 RTT=2 OFF=0 SECS=5 REPS=1 bash run.sh $S
