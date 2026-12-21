cd "$(dirname "$0")"
REPS=4 bash run.sh base short v11 v7 nginx
REPS=1 PERF=1 bash run.sh base short
