#!/bin/bash
clear
echo -e "\033[91m"
echo "╔══════════════════════════════════════════════════╗"
echo "║  GHOST TRACK v7.0 - 50+ DATA                   ║"
echo "║  CODESPACES + TELEGRAM + ENC HTML              ║"
echo "║  BY: @Rvpa_jomok                               ║"
echo "╚══════════════════════════════════════════════════╝"
echo -e "\033[0m"

echo -e "\033[32m[+] Installing...\033[0m"
pip install flask flask-cors requests

echo -e "\033[32m[+] Encoding HTML...\033[0m"
python3 encode.py

echo -e "\033[32m[+] Starting server...\033[0m"
python3 server.py
