cd "$(dirname "$0")"
P="new m,n m,X:1024:80:128 m,X:1280:80:128 m,X:1024:120:192 m,X:1536:80:128"
REPS=3 bash run.sh $P
echo "## 10G"; MBIT=10000 RTT=2 OFF=0 REPS=3 bash run.sh $P
echo "## long"; MBIT=300 RTT=160 SECS=9 REPS=3 bash run.sh $P
echo "## loss1G"; LOSS=0.1% RTT=40 REPS=4 bash run.sh $P
echo "## 100M"; MBIT=100 REPS=2 bash run.sh $P
