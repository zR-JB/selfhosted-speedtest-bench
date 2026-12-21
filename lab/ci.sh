#!/bin/bash
set -o pipefail
sudo apt-get update -qq
sudo apt-get install -qq -y "linux-tools-$(uname -r)" linux-tools-common >/dev/null
uname -r
lscpu | grep -E 'Model name|^CPU'
chmod +x bin/*/*
mkdir -p out
gcc -O2 -o lab/m lab/m.c
sudo bash lab/plan.sh 2>&1 | tee out/log.txt
sudo chmod -R a+r out
