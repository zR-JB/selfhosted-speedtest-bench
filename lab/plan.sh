cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
export PYSINK=1 FILEB=1024 CHUNK=256 DIR=up
echo "## loss100up"; MBIT=100 RTT=40 LOSS=1% SECS=11 REPS=6 bash run.sh base kn@:16,1024,1 kn@:16,64,1 kn@:4,1024 kn@:4,64
