#!/bin/bash
set -eo pipefail
mkdir -p out
sudo apt-get update -qq
sudo apt-get install -qq -y xvfb >/dev/null
docker pull -q openspeedtest/latest:latest
{ uname -r; lscpu | grep -E "Model name|^CPU"; } | tee out/log.txt
chmod +x bin/*/*
sudo -E bash lab/br.sh 2>&1 | tee -a out/log.txt
sudo chmod -R a+r out
