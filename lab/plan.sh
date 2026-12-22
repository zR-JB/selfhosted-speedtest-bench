cd "$(dirname "$0")"
export TERM=xterm RPS=1; unset DIR
P=m,X:1280:80:128
for r in 1 2 3; do
for f in "4096 4096" "1024 1024" "1024 256" "2048 2048" "512 512" "4096 64"; do set -- $f; echo "## file$1/$2"; FILEB=$1 CHUNK=$2 REPS=1 bash run.sh $P; done
echo "## file1024 aligned"; ALIGN=1 FILEB=1024 CHUNK=1024 REPS=1 bash run.sh $P
echo "## rust"; REPS=1 bash run.sh kn m,n
done
