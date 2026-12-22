cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
U="--stages upload --upload-duration 8s --skip-loaded-latency"; D="--stages download --download-duration 8s --skip-loaded-latency"
S="base kn@0 kn@128 kn@384 kn@100000"
export CLIARGS="$U"
echo "## loss100up"; MBIT=100 RTT=40 LOSS=1% REPS=3 bash run.sh $S
echo "## loss1000up"; MBIT=1000 RTT=40 LOSS=0.1% REPS=2 bash run.sh $S
echo "## 1Gup"; REPS=1 bash run.sh $S
export CLIARGS="$D"
echo "## loss100down"; MBIT=100 RTT=40 LOSS=1% REPS=3 bash run.sh $S
echo "## loss1000down"; MBIT=1000 RTT=40 LOSS=0.1% REPS=2 bash run.sh $S
echo "## 1Gdown"; REPS=1 bash run.sh $S
echo "## L300down"; MBIT=300 RTT=160 REPS=1 bash run.sh $S
echo "## 10Gdown"; MBIT=10000 RTT=2 OFF=0 REPS=1 bash run.sh $S
