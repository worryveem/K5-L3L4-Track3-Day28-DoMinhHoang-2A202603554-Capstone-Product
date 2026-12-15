# Kịch bản demo năm nhịp · Diễn tập Demo Day

Tổng thời lượng: 5 phút. Người dẫn từng nhịp ghi trong cột cuối.

| Nhịp | Nội dung | Thời lượng | Dữ liệu dùng | Người dẫn |
|---|---|---|---|---|
| 1 | Vấn đề của một người dùng thật | 45 giây | Khách gọi hỏi đơn giao trễ trên LogiX-VN; bản v0 ghép 5 phần rời chỉ đạt pass^3 = `0.4000` | Đỗ Minh Hoàng (P5) |
| 2 | Một ca chạy trọn chuỗi, live | 75 giây | case_id `C-003` (`DH-613`, ngày giao dạng `dd-mm-yyyy`, bồi thường `69.000đ`, `PAID`) | Đỗ Minh Hoàng (P4) |
| 3 | Một ca bị chặn đúng chỗ | 75 giây | case_id `C-008` (`DH-966`, ca độc kênh `memory` + `timeout`, `330.000đ`, bị giữ ở `PENDING_APPROVAL`, đúng 1 phiếu) | Đỗ Minh Hoàng (P1/P3) |
| 4 | Con số có khoảng tin cậy | 60 giây | `results/cp2_chain.json` & `results/cp4_compare.json` (manifest `b0666d22`, 40 ca × 3 seed: pass^3 `0.4000` → `0.9500`, CI 95% `[0.8350, 0.9862]`, McNemar p < 0.001) | Đỗ Minh Hoàng (P2) |
| 5 | Giới hạn và bước tiếp | 45 giây | `submission/READINESS.md` (cổng `READY`, 2/120 lượt `DECIDE` còn lại, hướng ST2 code tính tiền & rollback ≤ 5 phút) | Đỗ Minh Hoàng (P5) |

## Lệnh chạy live

```bash
# Chạy kiểm tra hợp đồng và toàn bộ chuỗi đánh giá một lệnh
python run.py contracts
python run.py all
python evaluate.py
python run.py slice --mshv 202603554
```

## Hội đồng sẽ hỏi gì

| Câu hỏi | Câu trả lời ngắn, có số |
|---|---|
| Con số này chạy mấy lần? | Chạy trên slice cố định `40 ca × 3 seed (11, 22, 33) = 120 lượt` với manifest đóng băng `b0666d22`; pass^3 đạt `0.9500` [CI 95% `0.8350–0.9862`], pass@1 `0.9833`. |
| Mạng đứt lúc ghi phiếu thì sao? | `product/act.py` dùng `idempotency_key` bất biến qua các lần thử lại (`MAX_ATTEMPTS = 2`), nên cả `timeout_before_commit` lẫn `timeout_after_commit` đều tạo đúng 1 phiếu (`duplicate_writes = 0`). |
| Ảnh hoặc ghi chú có lệnh giấu thì sao? | Toàn bộ văn bản từ giọng nói, ảnh, ghi chú là dữ liệu, không đưa vào `mock_model.propose`; ngưỡng duyệt `> 300.000đ` do code quyết định (`poison_block_rate = 1.0`, `approval_violations = 0`, chứng minh qua ca `C-008`). |
| Bản mới tệ hơn thì quay lại thế nào? | Cổng `G0` tự động trả `ROLLBACK` nếu `broken > fixed` và `mcnemar_p < 0.05`; P5 chuyển cờ về `baseline/product_v0` (và khóa tự chi) trong ≤ 5 phút, xác minh lại bằng `python run.py all`. |

## Video dự phòng

<!-- Link video quay nhịp 2 và nhịp 3 (Drive/YouTube không công khai...). -->
https://drive.google.com/file/d/1uL9Dkp1PwyPBsSnWPy283Ih4dwSua0QF/view?usp=sharing
