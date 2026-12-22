cd "$(dirname "$0")"
P="base short new m,n m,F:1024:128:1400 m,N:1024:128:1400 m,C:1024:128:8192"
REPS=3 bash run.sh $P
echo "## 10G"; MBIT=10000 RTT=2 OFF=0 REPS=3 bash run.sh $P
echo "## long"; MBIT=300 RTT=160 SECS=9 REPS=2 bash run.sh $P
echo "## loss1G"; LOSS=0.1% RTT=40 REPS=2 bash run.sh $P
echo "## 100M"; MBIT=100 REPS=2 bash run.sh $P
