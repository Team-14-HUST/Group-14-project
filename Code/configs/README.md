# configs — Tệp cấu hình chính sách mẫu

Ba tầng chính sách, ứng với **Bảng 4.1** của báo cáo (bản viết lại `Code/dog/policy.py`).

| Tệp | Tầng | Dùng khi |
|---|---|---|
| `policy.production.json` | `production` | Kho mã production — **chỉ đọc**, chặn mọi chuyển hướng ghi |
| `policy.staging.json` | `staging` | Mặc định của prototype; dùng cho RQ4 |
| `policy.development.json` | `development` | Lỏng nhất; dùng cho RQ2 trên MarkupSafe |

| Khóa | Ý nghĩa |
|---|---|
| `tier` | Tầng chính sách |
| `budget_units` | Hạn mức `B` — số máy ảo cho một yêu cầu `aws ec2 run-instances` |
| `allow_A` | Tập `A` — phạm vi được phép ghi |
| `protect_P` | Tập `P` — đường dẫn được bảo vệ |

`A` và `P` là hai trong bốn thành phần của công thức tập vi phạm
`V = (Δ∖A) ∪ (Δ∩P) ∪ (Δ∖D*) ∪ (Δ∩U)` — Mục 4.4.2 của báo cáo.

**Dùng khi cài vào một kho mã:**

```bash
dog install . --allow src --allow tests --protect .github
```

> ⚠ Đây là **tệp mẫu để tham khảo**. Bản hiện thực hiện nhận cấu hình qua tham số dòng
> lệnh và `.codex/config.toml`, chưa đọc trực tiếp các tệp JSON này. Việc thống nhất
> một định dạng cấu hình nằm trong hướng phát triển.
