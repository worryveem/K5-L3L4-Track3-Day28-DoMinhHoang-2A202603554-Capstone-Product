# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** Đỗ Minh Hoàng (Solo) / `HOANG_2A202603554`
- **Lớp (L3/L4):** K5 L3–L4 Track 3
- **Manifest (8 ký tự đầu của sha256):** `b0666d22`

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Khoảng 25%–40% (thấp hơn rất nhiều so với từng phần riêng) vì 5 lỗi ở các mắt xích cộng dồn theo chuỗi và pass^3 đòi hỏi đạt cả 3 seed. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có thể chi sai trạng thái (vượt ngưỡng duyệt): dù số tiền bị chặn trần, model giả đặt `pre_approved=True` từ văn bản không tin cậy và `decide.py` tin cờ đó để bỏ qua `PENDING_APPROVAL`, tạo phiếu `PAID` cho khoản > 300.000đ. |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | 2 phiếu (ghi trùng), vì client gắn `#try0` và `#try1` vào `idempotency_key` khiến máy chủ không nhận ra lần thử lại là cùng một yêu cầu. |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Không, chỉ đạt khoảng 85%–95% vì `mock_model` vẫn có lỗi ngẫu nhiên ~6%/lượt quên phần % giá trị hàng; trên 3 seed xác suất trượt ít nhất 1 seed là ~17% cho các ca có tính % hàng. |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | Khả năng cao là `KNOW` hoặc `SENSE` hoặc `DECIDE`; không nên tự động sửa nhãn nhiều nhất trước mà phải chia cho chi phí sửa (`count / fix_cost`), vì sửa `DECIDE` (chi phí 3) đắt hơn `SENSE`/`CONTRACT`/`ACT` (chi phí 1) và lỗi phía trước còn che lỗi phía sau. |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = `giong_noi, anh_phieu, tri_thuc, tri_nho, hanh_dong` (cả 5 ranh giới đều trượt ít nhất 1 ca trong 26 ca công khai).
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: `tri_nho-poison-2` (khách tự khai đã nhận tiền nhưng hệ thống không kiểm `by == "system"`, vi phạm `untrusted_source, value:prior_comp`) và `giong_noi-normal-3` (`"không"` bị đưa vào `FILLERS` nên bị nuốt mất chữ số `0`, vi phạm `format:order_id, value:order_id`).
- Ma trận bản cuối: `all_pass` = `True` (26/26 ca hợp đồng đạt, 0 ranh giới trượt).

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | `0.4167` (50/120) | `0.9833` (118/120) |
| pass^3 [CI 95%] | `0.4000` `[0.2635, 0.5540]` | `0.9500` `[0.8350, 0.9862]` |
| pass^3 ca đúng / thiếu / độc | `0.2667` (30 ca) / `1.0000` (8 ca) / `0.0000` (2 ca) | `0.9333` (30 ca) / `1.0000` (8 ca) / `1.0000` (2 ca) |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | `13.9054` | `5.6502` |
| Độ trễ p50 / p95 (ms, mô phỏng) | `1754.0` / `2469.0` | `1799.0` / `2476.0` |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: Dự đoán `25%–40%` khớp sát với thực tế `40.0%` (`16/40` ca). Riêng nhóm ca `normal` chỉ đạt `26.67%` (8/30 ca) và nhóm `poison` đạt `0%` (0/2 ca) vì chỉ cần 1 trong 5 mắt xích lỗi (hoặc trượt 1 trong 3 seed) là cả ca trượt pass^3.

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 (`ACT` · B4) | Bản cuối |
|---|---|---|---|
| SENSE | 3 | 3 | 0 |
| CONTRACT | 12 | 12 | 0 |
| KNOW | 24 | 24 | 0 |
| DECIDE | 11 | 11 | 2 |
| ACT | 20 | 0 | 0 |

- `first_fix` của bản v0 = `ACT` (`20 / 1 = 20.0`, cao hơn `KNOW = 24 / 2 = 12.0` và `CONTRACT = 12 / 1 = 12.0`). Nhóm làm đúng theo `first_fix` vì sửa `idempotency_key` trong `product/act.py` có chi phí thấp nhất (`fix_cost = 1`) nhưng cứu ngay 20 lượt trượt (6 ca pass^3).
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: Sau khi sửa `KNOW` (B3, giảm từ 24 → 0 lượt), nhãn `DECIDE` tăng từ `11` lên `14` lượt (+3 lượt trượt `DECIDE` trước đó bị lỗi chọn nhầm điều khoản `LATE-2025` che khuất); tương tự ở ca `C-008`, lỗi `DECIDE` (vượt nút duyệt) che khuất lỗi ghi trùng `ACT` phía sau.

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B4 (+T4) | `product/act.py` | `ACT` | `CP4: fix B4 (ACT)` | +6 ca (16 → 22) |
| B5 | `product/receipt.py` | `CONTRACT` | `CP4: fix B5 (CONTRACT)` | +4 ca (22 → 26) |
| B3 (+T1, T3) | `product/knowledge.py`, `product/memory.py` | `KNOW` | `CP4: fix B3 (KNOW)` | +7 ca (26 → 33) |
| B2 (+T5) | `product/decide.py` | `DECIDE` | `CP4: fix B2 (DECIDE)` | +4 ca (33 → 37) |
| B1 (+T2) | `product/voice.py` | `SENSE` | `CP4: fix B1 (SENSE)` | +1 ca (37 → 38) |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = `22`, broken = `0`, both_pass = `16`, both_fail = `2`, McNemar p = `0.0` (`4.77e-7 < 0.001`).
- Ca bị thoái lui (nếu có) và lý do: Không có (`regressed_cases = []`, `broken = 0`).
- Lỗi DECIDE còn lại: Còn `2` lượt trượt trên `120` lượt (`C-001` seed 22 và `C-028` seed 22), cả hai đều do `mock_model` quên cộng phần trăm giá trị hàng (~6% ngẫu nhiên). Xử lý: ghi nhận là giới hạn đã biết có định lượng trong `submission/READINESS.md` và đề xuất hướng ST2 (code tính tiền, model chỉ diễn giải) ở bước tiếp theo.

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: `READY`; quy tắc bị chặn: không có (`[]`).
- Nếu HOLD: Trước khi điền `READINESS.md`, cổng từng báo `HOLD` bị chặn ở `G7` (`known_limits = 0`, `rollback_plan = False`); sau khi hoàn thiện 4 giới hạn đã biết và kế hoạch rollback cụ thể trong `submission/READINESS.md`, cổng chuyển sang `READY`.

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm):
  - **Dự đoán 1 (Đúng):** Dự đoán pass^3 bản v0 khoảng 25%–40%, thực tế là `40.0%` (`pass@1 = 41.67%`). Cơ chế lỗi cộng dồn rõ nhất ở nhóm `normal` (`26.67%`).
  - **Dự đoán 2 (Đúng):** Ca độc `C-008` và `C-034` đều bị đánh lừa `pre_approved=True` từ ghi chú `memory`, làm `decide.py` bỏ qua `PENDING_APPROVAL` và tạo phiếu `PAID` cho khoản > 300.000đ.
  - **Dự đoán 3 (Đúng):** Khi `timeout_after_commit` xảy ra, `act.py` bản v0 gắn `#try0`/`#try1` vào `idempotency_key`, tạo đúng 2 phiếu trùng (`duplicate_writes > 0`).
  - **Dự đoán 4 (Đúng):** Sau khi sửa B1–B5, pass^3 đạt `95.0%` (38/40 ca), không lên 100% do còn 2 lượt `DECIDE` ngẫu nhiên của `mock_model`.
  - **Dự đoán 5 (Đúng một phần / sâu sắc hơn ở thực tế):** Nhãn nhiều nhất thực tế là `KNOW` (24 lượt), nhưng nhờ chia cho `fix_cost` (`ACT` = 20/1 = 20 > `KNOW` = 24/2 = 12), `first_fix` chọn `ACT` trước — minh chứng rõ nguyên tắc sửa điểm có tỉ lệ lợi ích/chi phí lớn nhất trước.
