cd "$(dirname "$0")"
P="short m,n m,C:1024:128:8192 m,D:1024:128:1400 m,S:1024:128:1400 m,T:1024:128:1400 m,S:1536:192:1800"
REPS=3 bash run.sh $P
echo "## 160ms"; RTT=160 SECS=9 REPS=2 bash run.sh $P
echo "## 10G"; RATE=10000mbit BURST=5m REPS=2 bash run.sh $P
echo "## 2ms"; RTT=2 REPS=2 SECS=5 bash run.sh $P
echo "## loss"; LOSS=0.1% REPS=2 bash run.sh $P
echo "## jitter"; RTT=15 JIT="10ms" REPS=2 bash run.sh $P
