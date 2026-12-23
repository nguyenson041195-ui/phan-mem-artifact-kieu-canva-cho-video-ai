#!/bin/bash
# Nén để tải lên qua Chrome (giới hạn khoảng 3,8 MB): bash nen.sh vao.mp4 ra.mp4
set -e; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); L=$(mktemp -d)
B=$(python3 -c "print(int(3.4*8e6/$D/1000-80))"); O="-c:v libx264 -preset slow -tune animation -b:v ${B}k -pix_fmt yuv420p -passlogfile $L/p"
ffmpeg -v error -y -i "$1" $O -pass 1 -an -f null - ; ffmpeg -v error -y -i "$1" $O -pass 2 -c:a aac -b:a 80k -movflags +faststart "$2"; rm -r "$L"
ls -l "$2"; [ $(stat -c %s "$2") -lt 3800000 ] || { echo "Còn quá 3,8 MB"; exit 1; }
