#!/bin/bash
# Dựng video hoàn chỉnh. Chạy trong xưởng: bash mk.sh ep4 film_tap.py mus_tap.py Tap4_ten_tap.mp4
set -e; ROOT=$(cd "$(dirname "$0")"; pwd); export PATH=$ROOT/ve/bin:$PATH PYTHONPATH=$ROOT
cd "$ROOT/$1"; F=$2; M=$3; O=$4; python3 $M; N=$(python3 -c "import json;print(round(json.load(open('tl.json'))[-1]['end']*30))"); H=$((N/2)); rm -f a.mp4 b.mp4
python3 $F 0 $H a & python3 $F $H $N b & wait; printf "file a.mp4\nfile b.mp4\n">l.txt; ffmpeg -v error -y -f concat -i l.txt -c copy vid.mp4
ffmpeg -v error -y -i vid.mp4 -i voice.wav -i mus.wav -i fx.wav -filter_complex "[1]aresample=44100,highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:makeup=2,asplit[v][k];[2]volume=.5[m];[m][k]sidechaincompress=threshold=.04:ratio=5:attack=20:release=300[md];[3]volume=.55[f];[v][md][f]amix=inputs=3:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=44100[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart $O
ffprobe -v error -show_entries format=duration,size -of csv $O; ffmpeg -v error -y -i $O -ac 1 -ar 16000 mix.wav
