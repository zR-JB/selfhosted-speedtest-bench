cd "$(dirname "$0")"
REPS=3 bash run.sh base short new m,n m,F:1024:128:1400
DIR=up REPS=3 bash run.sh base short new
echo "## 10G"; RATE=10000mbit BURST=5m REPS=3 bash run.sh base new m,n m,F:1024:128:1400 m,N:1024:128:1400 m,N:1024:128:1401 m,D:1024:128:1400
DIR=up RATE=10000mbit BURST=5m REPS=3 bash run.sh base short new
