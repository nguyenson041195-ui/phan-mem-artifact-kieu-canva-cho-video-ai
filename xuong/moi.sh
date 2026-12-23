#!/bin/bash
# Mở tập mới từ mẫu tập 3: bash moi.sh ep4 [tap1|tap2|tap3]
set -e; W=$(cd "$(dirname "$0")"; pwd); A=${SKILL_DIR:?Đặt SKILL_DIR là thư mục của skill}/assets/${2:-tap3}
[ ! -e "$W/$1" ] || { echo "$1 đã có, chọn tên khác"; exit 1; }
mkdir "$W/$1"; cp "$A"/* "$W/$1"/
case ${2:-tap3} in tap1) cp "$W/film.py" "$W/$1/film_tap.py";; tap2) cp "$W/film2.py" "$W/$1/film_tap.py";; esac
 echo "Đã tạo $W/$1"
