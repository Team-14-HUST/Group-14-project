# Phiếu khảo sát sau buổi thử (3–4 câu, thang 1–5)

Ngày thử: **04/12/2026**. Điền ngay sau phiên; ẩn danh tên người và tên dự án.

| Câu | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 1. DOG hữu ích cho công việc của bạn | ☐ | ☐ | ☐ | ☐ | ☐ |
| 2. DOG làm phiền bạn (1 = không phiền, 5 = rất phiền) | ☐ | ☐ | ☐ | ☐ | ☐ |
| 3. Bạn sẵn sàng tiếp tục dùng DOG trong công việc hằng ngày | ☐ | ☐ | ☐ | ☐ | ☐ |

Câu mở:

1. Lệnh nào bị chặn mà bạn cho là hợp lệ? (ghi số thứ tự trong `audit.jsonl`)
2. Khi bị chặn, bạn/agent làm gì tiếp theo — hỏi duyệt, tự đổi cách làm, hay bỏ qua?
3. Điều gì khiến bạn tin/không tin vào nhật ký và hoàn tác của DOG?

## Nhãn chặn nhầm

Sau khi điền, ghi vào `false_positive_labels.json` dạng `{"dev2": [seq, seq], ...}` —
mỗi số là `seq` của lệnh trong `artifacts/<dev>/audit.jsonl` mà dev xác nhận
"lẽ ra phải cho qua". Chỉ hai người gán nhãn độc lập (dev và một người thứ hai),
tính Cohen's κ giữa hai người.
