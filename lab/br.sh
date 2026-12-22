#!/bin/bash
# br.sh : Chrome uploads over the bench's topology (shaper 0, server 1, browser 2-3). Needs root.
cd "$(dirname "$0")"
docker run -d --rm --name ost --network none --cpuset-cpus 1 openspeedtest/latest:latest >/dev/null; A=$(docker inspect -f '{{.State.Pid}}' ost)
unshare -n sleep 3000 & S=$!; unshare -n sleep 3000 & C=$!; sleep .3
H="nsenter -t $A -n"; N="nsenter -t $S -n"; M="nsenter -t $C -n"
$H sh -c "ip link set lo up; ip link add va type veth peer name vb netns $S; ip addr add 10.9.1.1/24 dev va; ip link set va up; ip route add default via 10.9.1.2"
$N sh -c "ip link add vc type veth peer name vd netns $C; ip addr add 10.9.1.2/24 dev vb; ip addr add 10.9.2.1/24 dev vc; ip link set vb up; ip link set vc up; echo 1 >/proc/sys/net/ipv4/ip_forward"
$M sh -c "ip link set lo up; ip addr add 10.9.2.2/24 dev vd; ip link set vd up; ip route add default via 10.9.2.1"
r(){ $1 unshare -m sh -c "mount -t sysfs s /sys && echo $3 > /sys/class/net/$2/queues/rx-0/rps_cpus" || echo RPS failed; }
r "$H" va 2; r "$N" vb 1; r "$N" vc 1; r "$M" vd c
Xvfb :99 -screen 0 1280x900x24 -nolisten tcp >/dev/null 2>&1 & X=$!
export DISPLAY=:99 HNS="$H" SNAME
shape(){ for d in vc vb; do $N tc qdisc del dev $d root 2>/dev/null
 [ "$1" = 0 ] || { $N tc qdisc add dev $d root handle 1: netem delay 1000us limit 1000000; $N tc qdisc add dev $d parent 1:1 handle 10: tbf rate ${1}mbit burst $(($1 * 500)) limit 1250000000; $N tc qdisc add dev $d parent 10:1 handle 20: fq_codel; }; done; }
one(){ # one LABEL BIN "SERVER ENV" "PAGE ENV"
 local P=0; [ $2 = ost ] || { $H env $3 GM_H1_ADDR=10.9.1.1:7246 taskset -c 1 ../bin/$2/graphite-meter-server >/dev/null 2>&1 & P=$!; sleep .6; }
 echo -n "$LINK $1 | "; env $4 SPID=$P ANS=$A $M taskset -c 2-3 timeout 70 node br.mjs $2; [ $P = 0 ] || { kill $P; wait $P 2>/dev/null; }; pkill -9 -f gm-prof; sleep .3; rm -rf /tmp/gm-prof*; }
. ./brplan.sh
kill $S $C $X; docker rm -f ost >/dev/null
