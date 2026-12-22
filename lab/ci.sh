#!/bin/bash
set -eo pipefail
mkdir -p out
sudo apt-get update -qq
sudo apt-get install -qq -y "linux-tools-$(uname -r)" linux-tools-common strace >/dev/null
{ uname -r; lscpu | grep -E "Model name|^CPU"; } | tee out/log.txt
chmod +x bin/*/*
gcc -O2 -o lab/m lab/m.c
sudo bash lab/plan.sh 2>&1 | tee -a out/log.txt
sudo chmod -R a+r out
