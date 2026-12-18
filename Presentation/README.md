# Presentation — Slide báo cáo

Nhóm 14 · Đề tài 7TT · IT5440

| Thư mục | Nội dung |
|---|---|
| [`Final/`](Final/) | **Slide bảo vệ cuối kỳ** |
| [`Progress/`](Progress/) | Slide báo cáo tiến độ các buổi 18/11, 25/11, 02/12/2026 — giữ lại để đối chiếu |

## ⚠ Việc còn lại trước khi nộp

Thông báo (Mục 6) yêu cầu: *"Nộp slide bảo vệ dưới dạng **PDF và bản nguồn**. Giữ lại
các slide báo cáo tiến độ để đối chiếu."*

| Yêu cầu | Trạng thái |
|---|---|
| Bản nguồn (`.pptx`) | ✅ Có |
| Slide tiến độ giữ lại | ✅ Có, trong `Progress/` |
| **Bản PDF của slide cuối kỳ** | ❌ **Chưa có** — cần xuất từ PowerPoint |

**Cách xuất:** mở `Final/Slide_bao_cao_cuoi_ky_Nhom14.pptx` → *File → Export → Create
PDF/XPS* → lưu thành `Final/Slide_bao_cao_cuoi_ky_Nhom14.pdf` → commit.

## Số liệu trên slide — đã thống nhất với báo cáo

Theo nhận xét lần 2, các slide đã được sửa để khớp báo cáo:

| Nội dung | Trước | Sau |
|---|---|---|
| Số lần chặn nhầm ở đợt RQ3 (slide 24, 27, 34) | 7/9 | **6/9** |
| Mô tả đợt RQ3 (slide 11, 20–24, 34–35) | "4 lập trình viên qua Codex CLI" | **Phát lại chuỗi lệnh soạn sẵn, không qua agent** |
| Mục tiêu FPR (slide 27) | — | Giữ **< 10%**, ghi **"Chưa đạt"** |

Kiểm chứng lại: `cd Code/pilot && python analyze.py` → cột *Chặn nhầm* = `0, 3, 0, 3`.
