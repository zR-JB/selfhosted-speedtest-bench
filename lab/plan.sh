cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
echo "## trace"; TRACE=1 REPS=1 SECS=8 bash run.sh m,n m,X:1280:80:128 kn
echo "## perf"; TOP=110 PERF=1 PERFD=2 PERFS=4 REPS=1 bash run.sh m,X:1280:80:128 kn
