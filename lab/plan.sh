cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
perf record -q -a -o /tmp/warm -- sleep .2 >/dev/null 2>&1
echo "## perf"; TOP=70 PERF=1 PERFD=2 PERFS=3 REPS=1 bash run.sh m,n new
echo "## variants"; REPS=2 bash run.sh m,n new m,X:1280:80:128 m,Y:1280:120:192:120 m,Y:3000:120:256:120
echo "## 10G"; MBIT=10000 RTT=2 OFF=0 REPS=2 bash run.sh m,n base new
echo "## 100M"; MBIT=100 REPS=2 bash run.sh m,n base new
