cd "$(dirname "$0")"
P="short m,n m,C:1024:128:8192 m,D:1024:128:1400 m,F:1024:128:1400 m,F:1536:192:1800 m,F:2048:256:2400"
REPS=3 bash run.sh $P
echo "## 160ms"; RTT=160 SECS=9 REPS=2 bash run.sh $P
echo "## 10G"; RATE=10000mbit BURST=5m REPS=2 bash run.sh $P
echo "## loss"; LOSS=0.1% REPS=2 bash run.sh $P
