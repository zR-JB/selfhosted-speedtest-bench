cd "$(dirname "$0")"
P="m,n m,X:1280:80:128 m,Y:1280:80:128:60 m,Y:1280:120:128:80 m,Y:1280:120:192:120 m,Y:1280:160:128:100"
echo "## 10G"; MBIT=10000 RTT=2 OFF=0 REPS=4 bash run.sh $P
echo "## 1G"; REPS=2 bash run.sh $P
echo "## up1G"; DIR=up REPS=3 bash run.sh base short new
echo "## up100M"; DIR=up MBIT=100 REPS=2 bash run.sh base short new
echo "## up10G"; DIR=up MBIT=10000 RTT=2 OFF=0 REPS=3 bash run.sh base short new
echo "## uplong"; DIR=up MBIT=300 RTT=160 SECS=9 REPS=2 bash run.sh base short new
echo "## uploss"; DIR=up LOSS=0.1% RTT=40 REPS=2 bash run.sh base short new
