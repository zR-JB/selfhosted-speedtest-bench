cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
export PYSINK=1 FILEB=1024 CHUNK=256
S="base tee kn@1280,128,100,3072,192,0 kn@1280,128,100,3072,192,1,0 kn@1280,128,100,3072,192,0,0 kn@1280,256,100,3072,512 kn@2048,512,100,3072,1024,0,0"
R="base tee kn@:4,1024 kn@:4,256 kn@:8,512 kn@:2,128 kn@:1,1"
echo "## L300"; MBIT=300 RTT=160 SECS=11 REPS=3 bash run.sh $S
echo "## L1000"; MBIT=1000 RTT=100 SECS=8 REPS=2 bash run.sh $S
export DIR=up
echo "## L300up"; MBIT=300 RTT=160 SECS=11 REPS=3 bash run.sh $R
echo "## loss100up"; MBIT=100 RTT=40 LOSS=1% SECS=11 REPS=3 bash run.sh $R
echo "## 1Gup"; SECS=6 REPS=1 bash run.sh $R
echo "## 10Gup"; MBIT=10000 RTT=2 OFF=0 SECS=6 REPS=2 bash run.sh $R
