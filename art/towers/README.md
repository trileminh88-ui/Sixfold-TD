# Hình và hoạt hoạ trụ (bản duyệt 01/01/2027)

Chưa nối vào mã game.

- `sprites/single/`, `sprites/dual/`: sprite chốt của 6 trụ đơn và 15 trụ đôi, mỗi trụ 3 dạng.
- `sprites/triple/`: 20 trụ ba theo nhân vật truyền thuyết, mỗi trụ 2 dạng (64×64). Dựng lại: trong `src/v27/` chạy lần lượt `e f g h i j` (`.py`).
- Hoạt hoạ đòn đánh trụ ba (đã duyệt 01/01/2027): `anim/triple-1.gif` … `triple-6.gif`; chạy `src/v27/` trước (như trên), rồi `src/v28/` (`q.py`, `fix.py`), `src/v29/b2.py`, `src/v30/b3.py`.
- `anim/`: GIF duyệt hoạt hoạ (trụ đơn/đôi: mỗi file 3 dạng, 24 khung, 80 ms/khung). Đây là bản xem, có nền, quái và trụ mẫu; không phải sprite sheet cho game.
- `src/`: script Python (Pillow) đã dựng hình, giữ nguyên cấu trúc thư mục làm việc. Chạy từ trong đúng thư mục `vNN`. Một số script cũ trỏ tới file không đưa vào repo nên không chạy lại được.

Cấp 4 = dạng 3 + cờ hội ngũ sắc (mới có bản thử Kỳ lân, xem `src/v19/`).
