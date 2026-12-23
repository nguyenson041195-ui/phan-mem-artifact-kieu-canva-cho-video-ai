# phan-mem-artifact-kieu-canva-cho-video-ai

Bàn dựng video AI kiểu Canva, chạy dưới dạng artifact trên Claude, kèm xưởng dựng phim hoạt hình "phá án vật liệu" và các video đã dựng.

## Có gì trong đây

| Thư mục | Nội dung |
|---|---|
| `studio/project/` | Mã nguồn artifact "Studio video AI" (khung Design của Claude): `canvas.json` và `Main.dc.html`. Có xưởng tạo AI (video, ảnh, giọng, nhạc), khung xem 9:16 có vùng an toàn, bảng thuộc tính và hiệu ứng, dòng thời gian nhiều lớp có keyframe, nút xuất lệnh cho Claude và gói CapCut. |
| `trang-xem/` | Trang xem video (`index.html`). Trang này phát file `video.mp4` đặt cùng thư mục; chép `videos/Tap4_chon_vat_lieu.mp4` vào đó với tên `video.mp4` khi dùng. |
| `xuong/` | Xưởng dựng phim: vẽ hình bằng cairo, giọng nam AI (Supertonic 3), máy nghe lại để kiểm tra lời, nhạc và tiếng động tự tạo. |
| `xuong/ep4/` | Tập 4 "Phá án: chọn vật liệu khi xây nhà", 64,1 giây: lời (`script.json`), thời gian từng câu (`tl.json`), hình (`film_tap.py`), tiếng (`mus_tap.py`). |
| `xuong/thu10/` | Bản thử 11 giây làm trước đó. |
| `videos/` | Video đã dựng, 1080×1920, 30 fps. |

## Dựng lại một tập

Cần `ffmpeg`, Python 3 và mạng để tải mô hình (khoảng 190 MB, chỉ một lần).

```bash
bash xuong/setup.sh ~/xuong-dung       # tạo xưởng mới: chép script, tạo ve/, tải mô hình giọng và mô hình nghe
cp -r xuong/ep4 ~/xuong-dung/
cd ~/xuong-dung/ep4 && ../ve/bin/python ../tts2.py   # đọc lời ra voice.wav và tl.json
PYTHONPATH=.. ../ve/bin/python ../sh.py film_tap.py 4 hook:0:.9 thep:3:.9 cat:3:.9 cta:0:.5   # xem thử sheet.png
cd .. && bash mk.sh ep4 film_tap.py mus_tap.py Tap4_chon_vat_lieu.mp4
cd ep4 && ../ve/bin/python ../kiem.py Tap4_chon_vat_lieu.mp4
```

`setup.sh` chép script sang thư mục khác, nên đừng trỏ nó vào chính `xuong/`.

## Nguồn số liệu của Tập 4

- Ghi nhãn trên thanh thép vằn: TCVN 1651-2:2018, theo tài liệu của Sở KH&CN Hải Phòng.
- Bảo hành xi măng hỗn hợp 60 ngày: TCVN 6260:2020.
- Bùn, bụi, sét trong cát tối đa 3% cho bê tông B30 trở xuống: TCVN 7570:2006, Bảng 2, theo Tạp chí KHCN Xây dựng (IBST), 2019. Cần đối chiếu lại với bản gốc của tiêu chuẩn.
- Ngày "15/12/2026" trên bao xi măng là ngày minh họa.

Giọng trong video là giọng đọc AI.
