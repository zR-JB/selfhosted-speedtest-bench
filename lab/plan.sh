cd "$(dirname "$0")"
export TERM=xterm; unset DIR
D="--download-duration 5s --upload-duration 5s --stages"
perf record -q -a -o /tmp/warm -- sleep .2 >/dev/null 2>&1
echo "## perf cli"; PERF=1 PERFS=4 REPS=1 TOP=60 CLIARGS="$D download" bash run.sh new
echo "## perf lanes"; PERF=1 PERFS=4 REPS=1 TOP=30 bash run.sh new
echo "## cli one cpu"; REPS=2 CPUC=2 CLIARGS="$D download" bash run.sh new
echo "## cli"; REPS=3 CLIARGS="$D download" bash run.sh new
echo "## lanes tick16"; REPS=2 TICK=16 bash run.sh new
echo "## lanes tick16 lowat"; REPS=2 TICK=16 LOWAT=1048576 bash run.sh new
echo "## lanes tick2"; REPS=2 TICK=2 bash run.sh new
echo "## lanes cpu23"; REPS=2 CLI=2,3 bash run.sh new
echo "## lanes"; REPS=2 bash run.sh new
