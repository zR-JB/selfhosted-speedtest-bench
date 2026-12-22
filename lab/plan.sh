cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
sysctl net.ipv4.tcp_congestion_control
echo "## ten"; MBIT=10000 RTT=2 OFF=0 SECS=6 REPS=2 bash run.sh base new kn@1280,125,1000,75,100,5 kn@1792,125,1000,75,150,5 kn@1792,100,1000,50,150,5 kn@1536,100,1000,50,150,5 kn@1280,100,1000,50,150,5 kn@1536,100,500,50,150,5 kn@2048,100,1000,50,150,5
echo "## gig"; SECS=6 REPS=2 bash run.sh base new kn@1280,125,1000,75,100,5
