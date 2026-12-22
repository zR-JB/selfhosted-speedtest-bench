cd "$(dirname "$0")"
P="m,n base short new"
echo "## 1G"; REPS=3 bash run.sh $P
echo "## 100M"; MBIT=100 REPS=2 bash run.sh $P
echo "## 10G"; MBIT=10000 RTT=2 OFF=0 REPS=4 bash run.sh $P
echo "## long"; MBIT=300 RTT=160 SECS=9 REPS=2 bash run.sh $P
echo "## loss"; LOSS=0.1% RTT=40 REPS=3 bash run.sh $P
echo "## loss100"; LOSS=1% RTT=40 MBIT=100 REPS=2 bash run.sh $P
