#!/bin/bash
# Tạo xưởng dựng phim: bash setup.sh /duong/dan/xuong   (tải khoảng 190 MB, chỉ cần một lần)
set -e; W=${1:?Thiếu thư mục xưởng}; S=$(cd "$(dirname "$0")"; pwd); mkdir -p "$W"; W=$(cd "$W"; pwd)
cp "$S"/*.py "$S"/*.sh "$W"/; cd "$W"
command -v ffmpeg >/dev/null || { echo "Thiếu ffmpeg"; exit 1; }
[ -x ve/bin/python ] || python3 -m venv ve
ve/bin/pip -q install "sherpa-onnx==1.13.8" numpy soundfile cairocffi
U=https://github.com/k2-fsa/sherpa-onnx/releases/download
get(){ [ -d "$2" ] || { curl -fsSL --retry 3 -o m.tar.bz2 "$U/$1/$2.tar.bz2"; tar xjf m.tar.bz2; rm m.tar.bz2; }; }
get tts-models sherpa-onnx-supertonic-3-tts-int8-2026-05-11
get asr-models sherpa-onnx-zipformer-vi-int8-2025-04-20
mkdir -p ~/.fonts
for k in ExtraBold SemiBold; do [ -s ~/.fonts/BVP-$k.ttf ] || curl -fsSL -o ~/.fonts/BVP-$k.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/bevietnampro/BeVietnamPro-$k.ttf; done
fc-cache -f; fc-list | grep -q "Be Vietnam Pro ExtraBold" || { echo "Chưa có font Be Vietnam Pro"; exit 1; }
ve/bin/python -c "import cairocffi,sherpa_onnx,soundfile"; echo "Xưởng sẵn sàng: $W"
