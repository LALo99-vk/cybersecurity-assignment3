#!/bin/bash

if [ -z "$1" ]; then
    echo "Usage: $0 <target_ip>"
    exit 1
fi

TARGET=$1
DATE=$(date +%Y-%m-%d)
OUTPUT="scan_${TARGET}_${DATE}.txt"

PORTS=(21 22 80 443 3306)
OPEN_COUNT=0

echo "Scan Report for $TARGET on $DATE" > $OUTPUT
echo "--------------------------------------" >> $OUTPUT
echo "Scanning $TARGET..." >> $OUTPUT

for PORT in "${PORTS[@]}"; do
    timeout 1 bash -c "</dev/tcp/$TARGET/$PORT" 2>/dev/null
    
    if [ $? -eq 0 ]; then
        echo "Port $PORT: OPEN" | tee -a $OUTPUT
        ((OPEN_COUNT++))
    else
        echo "Port $PORT: CLOSED" >> $OUTPUT
    fi
done

echo "Total OPEN ports: $OPEN_COUNT" | tee -a $OUTPUT
