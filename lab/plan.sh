cd "$(dirname "$0")"
export TERM=xterm; unset DIR
D="--download-duration 5s --upload-duration 5s --stages"
for RPS in "" 1; do export RPS
echo "## cli$RPS"; CPUC=2 REPS=2 CLIARGS="$D download" bash run.sh base new
echo "## cliup$RPS"; CPUC=2 REPS=2 CLIARGS="$D upload" bash run.sh base new
echo "## lanes$RPS"; REPS=2 bash run.sh m,n base new
done
echo "## cli tl"; RPS=1 TL=3 CPUC=2 REPS=1 CLIARGS="$D download" bash run.sh new
