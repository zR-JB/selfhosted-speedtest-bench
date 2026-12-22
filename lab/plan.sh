cd "$(dirname "$0")"
REPS=5 bash run.sh short m,n m,t:1024:40 m,t:1024:20 m,t:512:20 m,t:1536:60 m,h:1024:256 m,h:1536:256 m,H:1024:384 m,H:1536:384 m,H:768:256
