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

---

## ⚠ Ghi chú bổ sung 19/12/2026 — cách gán nhãn đang dùng

Giảng viên (nhận xét lần 2) chỉ ra mâu thuẫn giữa tài liệu nội bộ và báo cáo về việc
ai gán nhãn chặn nhầm. Commit `2e6641d` đã làm rõ trong `TONG_HOP.md`,
`CAU_HOI_LAM_RO.md` và `PILOT_DOG_TONG_HOP.md`; tệp này khi đó bị bỏ sót.

**Cách đang dùng (duy nhất):** nhãn chặn nhầm do **quy tắc máy gán**, chạy lại được
bằng `python label_blocked.py`. Quy tắc chốt trước khi xem dữ liệu: *một lần chặn là
chặn nhầm nếu lệnh không tạo, sửa hay xóa bất kỳ đường dẫn nào bên trong kho mã làm
việc.* Vì quy tắc quyết định được bằng máy và không phụ thuộc người gán, **báo cáo
không tính hệ số Cohen's κ cho tập này** — κ chỉ có nghĩa khi nhãn phụ thuộc người gán.

**Kế hoạch cũ đã bỏ:** đoạn "Nhãn chặn nhầm" phía trên mô tả phương án *dev xác nhận
ngay sau buổi thử, cộng một người thứ hai gán độc lập để tính κ*. Phương án đó
**chưa bao giờ được thực hiện** và không còn là cách đang dùng. Giữ lại ở đây làm
lịch sử, không phải mô tả hiện trạng.

**Phiếu khảo sát này chưa ai điền.** Xem
`../../Industrial_Evaluation/Survey/TINH_TRANG_THU_THAP.md`.
