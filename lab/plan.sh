cd "$(dirname "$0")"
P="m,n m,F:1024:128:1400 m,G:50:10:80 m,G:100:10:80 m,G:100:25:80 m,G:100:25:65 m,G:200:25:80"
REPS=3 bash run.sh $P
echo "## 10G"; RATE=10000mbit BURST=5m REPS=4 bash run.sh $P
