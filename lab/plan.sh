cd "$(dirname "$0")"
P="m,rcv,e m,rcv,r:64 m,rcv,r:256 m,rcv,a:40:512 m,rcv,a:80:512 m,rcv,a:160:1024"
DIR=up REPS=3 bash run.sh base short $P
echo "## 100M"; DIR=up RATE=100mbit BURST=50k REPS=2 bash run.sh base short $P
echo "## 10G"; DIR=up RATE=10000mbit BURST=5m REPS=2 bash run.sh base short $P
echo "## 160ms"; DIR=up RTT=160 SECS=9 REPS=2 bash run.sh base short $P
