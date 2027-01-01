# Hình và hoạt hoạ trụ (bản duyệt 01/01/2027)

Hình đứng đã nối vào mã game trên nhánh `feat/full-logic`; hoạt hoạ chưa.

- `sprites/single/`, `sprites/dual/`: sprite chốt của 6 trụ đơn và 15 trụ đôi, mỗi trụ 3 dạng; 6 trụ đơn có thêm dạng pure (`-5`).
- `sprites/triple/`: 20 trụ ba theo nhân vật truyền thuyết, mỗi trụ 2 dạng (64×64). Dựng lại: trong `src/v27/` chạy lần lượt `e f g h i j` (`.py`).
- Hoạt hoạ đòn đánh trụ ba (đã duyệt 01/01/2027): `anim/triple-1.gif` … `triple-6.gif`; chạy `src/v27/` trước (như trên), rồi `src/v28/` (`q.py`, `fix.py`), `src/v29/b2.py`, `src/v30/b3.py`.
- `anim/`: GIF duyệt hoạt hoạ (trụ đơn/đôi: mỗi file 3 dạng, 24 khung, 80 ms/khung). Đây là bản xem, có nền, quái và trụ mẫu; không phải sprite sheet cho game.
- `src/`: script Python (Pillow) đã dựng hình, giữ nguyên cấu trúc thư mục làm việc. Chạy từ trong đúng thư mục `vNN`. Một số script cũ trỏ tới file không đưa vào repo nên không chạy lại được.

- Bản sửa 01/01/2027: voi dạng 2–3, cá chép dạng 3, ngựa dạng 3 và 6 dạng pure. Script ở `src/v31/` (bản cuối: `L*n`, `W3e`, `W5r`, `F3e`, `F5g`, `N5g`, `E5dh`, `D5g`; đổi tên khi chép vào `sprites/single/`). Phần dựng ảnh so sánh ở cuối script có đường dẫn máy làm việc và có thể báo lỗi sau khi đã lưu hình. Hoạt hoạ voi, cá chép, ngựa trong `anim/single/` đã dựng lại theo hình mới: trong `src/v31/` chạy `anim_single.py voi ngua` và `anim_carp.py`. 6 dạng pure: `anim/single/pure-1.gif` (voi, cú, nghê), `pure-2.gif` (cá chép, gà, ngựa); dựng bằng `src/v31/anim_pure.py`.

Cấp 4 = dạng 3 + cờ hội ngũ sắc (mới có bản thử Kỳ lân, xem `src/v19/`).
