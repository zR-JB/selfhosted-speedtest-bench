cd "$(dirname "$0")"
export TERM=xterm; unset DIR
D="--download-duration 5s --upload-duration 5s --stages"
echo "## cli down"; REPS=2 CLIARGS="$D latency,download --latency-duration 1s" bash run.sh base new
echo "## cli down nolat"; REPS=2 CLIARGS="$D download" bash run.sh base new
echo "## cli down slowping"; REPS=2 CLIARGS="$D latency,download --latency-duration 1s --loaded-ping slow" bash run.sh new
echo "## cli down 3 streams"; REPS=1 CLIARGS="$D download --streams 3" bash run.sh new
echo "## cli up"; REPS=2 CLIARGS="$D latency,upload --latency-duration 1s" bash run.sh base new
echo "## cli up nolat"; REPS=2 CLIARGS="$D upload" bash run.sh base new
echo "## lanes"; REPS=2 bash run.sh base new
echo "## perf cli"; PERF=1 PERFS=4 REPS=1 TOP=40 CLIARGS="$D download" bash run.sh new
echo "## perf lanes"; PERF=1 PERFS=4 REPS=1 TOP=40 bash run.sh new
