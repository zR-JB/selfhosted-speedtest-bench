cd "$(dirname "$0")"
P="m,rcv,r:512 m,rcv,T:8:1024 m,rcv,T:16:1024 m,rcv,T:24:1024 m,rcv,T:16:512"
export DIR=up
REPS=3 bash run.sh base short $P
echo "## 100M"; RATE=100mbit BURST=50k REPS=2 bash run.sh base $P
echo "## 10G"; RATE=10000mbit BURST=5m REPS=2 bash run.sh base short $P
echo "## 160ms"; RTT=160 SECS=9 REPS=2 bash run.sh base $P
unset DIR; echo "## send"; REPS=3 bash run.sh new m,F:1024:128:1400 m,N:1024:128:1400
echo "## send160ms"; RTT=160 SECS=9 REPS=2 bash run.sh new m,F:1024:128:1400 m,N:1024:128:1400
