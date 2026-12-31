# Element TD (bản web)

Dự án làm lại Element TD (custom map Warcraft 3) thành game web: giữ cơ chế gốc, chỉnh chỉ số cho cân bằng hơn.

Hiện repo có **bộ mô phỏng cân bằng**. Game web chưa bắt đầu.

## Chạy mô phỏng

Repo không kèm file map và dữ liệu trích nguyên từ map. Cần bản `Element TD 4.3b.w3x` của bạn:

```bash
pip install mpyq
python3 tools/extract.py "duong/dan/Element TD 4.3b.w3x"   # tạo sim/data.json
node sim/sim.mjs current arrow70    # 4.3b và vòng 2; không tham số = mọi bộ luật
node sim/sens.mjs arrow70           # kiểm độ nhạy
node sim/export.mjs                 # xuất sim/towers-round2.csv
```

## Luật vòng 2 (`arrow70`)

- Sát thương hiệu dụng: `DPS = 1.73 × Cost × (Cost/50)^0.2 × K × V`
- K theo số nguyên tố: 1,0 (đơn), 1,1 (đôi), 1,2 (ba và Periodic)
- V theo vai trò: 1,0 (sát thương), 0,6 (làm chậm, giảm giáp, khuếch đại), 0,5 (buff, phân thân)
- Làm chậm, giảm giáp, khuếch đại giảm một nửa và chỉ hiệu ứng mạnh nhất có tác dụng
- Arrow Tower và Periodic còn 70% sát thương

## Kết quả (1,00 = đội hình trung vị trong 57 đội)

| Chỉ tiêu | 4.3b | Vòng 2 | Mục tiêu |
| --- | --- | --- | --- |
| Đội mạnh nhất | 1,57 | 1,28 | ≤ 1,15 |
| Đội yếu nhất | 0,40 | 0,63 | |
| Mạnh nhất khi lệch ước lượng ±30% | 1,49–1,74 | 1,35–1,49 | ≤ 1,15 |

Mô phỏng dùng ước lượng cho sát thương kỹ năng, chưa tính đường đi, vị trí trụ, tầm bắn và tốc độ quái.
Dùng để so các bộ số với nhau, không để dự đoán ván chơi thật.

## Việc tiếp theo

- [ ] Vòng 3: thu hẹp khoảng cách đội 4–6 nguyên tố với đội 2–3, giảm vai trò Arrow Tower, giảm máu wave 56
- [ ] Bản chơi thử trên web (1 map, trụ nguyên tố, vài chục wave)
