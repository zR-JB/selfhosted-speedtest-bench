cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
P="m,n m,X:1280:80:128 kn"
for r in 1 2 3; do echo "## py"; PYSINK=1 REPS=1 FILEB=1024 CHUNK=256 bash run.sh $P; echo "## c"; REPS=1 FILEB=1024 CHUNK=256 bash run.sh $P; done
echo "## py10G"; PYSINK=1 MBIT=10000 RTT=2 OFF=0 FILEB=1024 CHUNK=256 REPS=2 bash run.sh $P
echo "## perf"; PYSINK=1 TOP=60 PERF=1 PERFD=2 PERFS=4 REPS=1 bash run.sh m,X:1280:80:128 kn
