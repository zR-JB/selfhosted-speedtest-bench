cd "$(dirname "$0")"
export TERM=xterm RPS=1 REPS=1; unset DIR
sysctl net.ipv4.tcp_congestion_control
B="base new kn"
p(){ echo "## $1"; shift; env "$@" bash run.sh $B; }
p gig SECS=6; p ten MBIT=10000 RTT=2 OFF=0 SECS=6; p hund MBIT=100 SECS=6
p l300_160 MBIT=300 RTT=160 SECS=10; p l300_100 MBIT=300 RTT=100 SECS=10; p l500_80 MBIT=500 RTT=80 SECS=10; p l200_250 MBIT=200 RTT=250 SECS=12; p l1000_160 RTT=160 SECS=12; p l100_100 MBIT=100 RTT=100 SECS=8
p loss.1_40 LOSS=0.1% RTT=40 SECS=8; p loss1_20 LOSS=1% RTT=20 SECS=8; p loss.01_40 LOSS=0.01% RTT=40 SECS=8; p fifo MBIT=300 RTT=30 FIFO=200 SECS=6
