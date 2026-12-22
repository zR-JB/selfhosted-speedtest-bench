cd "$(dirname "$0")"
P="m,n m,h:1024:256 m,h:1024:128 m,h:768:128 m,c:1024:256:9216 m,c:1024:128:8192 m,C:1024:256:9216 m,C:1024:128:8192 m,C:1536:256:10240"
REPS=4 bash run.sh short $P
echo "## 160ms"; RTT=160 SECS=9 REPS=2 bash run.sh short m,n m,h:1024:256 m,C:1024:128:8192
echo "## 10G"; RATE=10000mbit BURST=5m REPS=2 bash run.sh short m,n m,h:1024:256 m,C:1024:128:8192
echo "## 100M"; RATE=100mbit BURST=50k REPS=2 bash run.sh short m,n m,h:1024:256 m,C:1024:128:8192
