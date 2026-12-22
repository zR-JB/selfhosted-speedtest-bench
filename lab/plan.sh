cd "$(dirname "$0")"
export TERM=xterm; unset DIR
D="--download-duration 4s --upload-duration 4s --stages"
perf record -q -a -o /tmp/warm -- sleep .2 >/dev/null 2>&1
echo "## storm"; TL=2.5 PERF=1 PERFD=.8 PERFS=.5 REPS=1 TOP=45 CLIARGS="$D download" bash run.sh new
echo "## steady"; PERF=1 PERFD=4 PERFS=.5 REPS=1 TOP=45 CLIARGS="$D download" bash run.sh new
echo "## 6 streams 1 conn delay"; TL=2.5 REPS=1 CLIARGS="$D download --streams 1" bash run.sh new
