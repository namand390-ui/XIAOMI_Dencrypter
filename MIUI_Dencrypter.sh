
#!/bin/bash

clear

GREEN='\033[0;32m'
CYAN='\033[0;36m'
RED='\033[0;31m'
RESET='\033[0m'

echo -e "${CYAN}========================================"
echo "             XIAOMI DECRYPTOR"
echo "=============================================="
echo -e "${GREEN}[+] Secret Album Recovery Tool${RESET}"
echo -e "${CYAN}----------------------------------------${RESET}"


echo ""
echo " [1] Decrypt Image (.lsa)"
echo " [2] Decrypt Video (.lsav)"
echo " [3] Exit"
echo ""

read -p "Select an operation: " choice

case $choice in
    1)
        echo "Starting image decryption..."
        python main.py
        ;;
    2)
        echo "Starting video decryption..."
        python main.py
        ;;
    3)
        echo "Exiting MIUI Decryptor..."
        exit 0
        ;;
    *)
        echo "Invalid choice!"
        exit 1
        ;;
esac
