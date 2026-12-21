cd "$(dirname "$0")"
zgrep -hE "IRQ_TIME_ACC|TICK_CPU" /boot/config-$(uname -r)
REPS=4 bash run.sh base short nginx
REPS=2 PERF=1 bash run.sh base short
REPS=1 TRACE=1 bash run.sh base short
