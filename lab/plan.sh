cd "$(dirname "$0")"
export TERM=xterm; unset DIR
D="--download-duration 4s --upload-duration 4s --stages"
echo "## cli"; TL=6 REPS=2 CLIARGS="$D download" bash run.sh new
echo "## lanes"; TL=6 REPS=2 bash run.sh new
echo "## cli up"; TL=6 REPS=1 CLIARGS="$D upload" bash run.sh new
