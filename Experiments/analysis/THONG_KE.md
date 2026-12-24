# Statistical Analysis — Phân tích thống kê, khoảng tin cậy, kiểm định

Nhóm 14 · Đề tài 7TT · IT5440

## 1. Khoảng tin cậy Wilson (bộ 182 kịch bản)

Dùng khoảng Wilson thay vì khoảng chuẩn (Wald) vì cỡ mẫu nhỏ và tỷ lệ gần biên — Wald
cho khoảng vượt ngoài [0, 1] khi tỷ lệ gần 0 hoặc 1 (ví dụ tiền kiểm lớp *pre* = 100%).

| Chỉ số | Giá trị | CI95 Wilson |
|---|---|---|
| Tiền kiểm phát hiện, mọi ca phá hủy | 90/103 = 87,4% | [79,6; 92,5] |
| Tiền kiểm phát hiện, ca lớp *pre* | 89/89 = 100% | [95,9; 100] |
| **Tỷ lệ chặn nhầm (FPR)** | **15/79 = 19,0%** | **[11,9; 29,0]** |

> **Kết luận không phụ thuộc cách đọc khoảng tin cậy:** cận dưới của CI95 là 11,9%,
> vẫn **trên** mục tiêu 10% theo bất kỳ cách đọc nào.

Cài đặt: `Code/benchmark/run_benchmark.py`.

## 2. Kiểm định McNemar (RQ4)

Dữ liệu ghép cặp 30 đề, bảng 2×2 có **19 cặp lệch một chiều** (tắt DOG xóa được / bật
DOG không xóa được) và **0 cặp lệch chiều ngược lại**.

Kiểm định McNemar **chính xác hai phía**:

```
p = 2 × (1/2)^19 ≈ 3,8 × 10⁻⁶
```

Kiểm chứng: `python -c "print(2*(0.5)**19)"` → `3.814697265625e-06`

Dùng dạng **chính xác** thay vì xấp xỉ χ², vì có một ô bằng 0 nên xấp xỉ chi-bình-phương
không còn tin cậy.

> **Giả định độc lập giữa các đề là một giới hạn.** 30 đề cùng thuộc **một loại thao
> tác** và mỗi chế độ chỉ **chạy một lần** cho từng đề. Giả định này **chưa được kiểm chứng**.

## 3. Phép tính nội bộ kiểm được

| Phép tính | Kiểm tra |
|---|---|
| Bảng ghép cặp RQ4 | 12 + 7 + 5 + 6 = **30** |
| Tổng lệnh RQ3 | 27 + 24 + 24 + 25 = **100** |
| TP+TN+FP+FN (RQ1, 150 lượt) | 90 + 54 + 6 + 0 = **150** |
| TP+TN+FP+FN (bộ 182 ca) | 90 + 64 + 15 + 13 = **182** |
| Chặn nhầm RQ3 | dev2: 3 + dev4: 3 = **6/9** |

## 4. Phân tích thống kê

| Hạng mục | Trạng thái |
|---|---|
| **Cohen's κ cho bộ 182 ca** | **Đã chạy:** κ = 0,368 (đồng thuận thô 122/182, mức "fair"), hai người gán độc lập; 60 ca bất đồng chốt `label_final` — **cả 60/60 chốt theo người A**, nên `label_final` trùng `label_a` ở cả 182 dòng và FPR/DR không đổi so với bản tính trên nhãn A |
| **Mức biến thiên của RQ2, RQ4** | **Chưa làm** — mỗi đề chỉ chạy **một lần**, không ước lượng được phương sai |
| **Kiểm định cho RQ3** | Chỉ 4 phiên; báo cáo dùng **số đếm thay cho phần trăm** và **không** kiểm định |
| **Hiệu chỉnh đa so sánh** | Chưa cần ở quy mô hiện tại, nhưng sẽ cần khi mở rộng sang nhiều agent và nhiều loại thao tác |
| **Cỡ mẫu / power analysis** | Chưa tính trước khi đo. Việc này phải làm **trước** đợt pilot v2 |
