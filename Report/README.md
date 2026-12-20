# Report — Báo cáo tiểu luận tiếng Việt

Nhóm 14 · Đề tài 7TT · IT5440

| Tệp | Nội dung |
|---|---|
| [`Nhom-14-De-tai-7TT.pdf`](Nhom-14-De-tai-7TT.pdf) | **Bản chấm chính thức** — 55 trang |
| [`Tai_lieu_bo_sung/Tieu_luan_rut_gon/`](Tai_lieu_bo_sung/Tieu_luan_rut_gon/) | **Mã nguồn LaTeX** của bản trên |
| [`Tai_lieu_bo_sung/`](Tai_lieu_bo_sung/) | Dữ liệu, minh chứng, tài liệu làm việc |

## Về tệp `.docx`

Cấu trúc đề xuất ở Mục 6 của thông báo liệt kê `Bao_cao_tieu_luan.docx`.
**Báo cáo của nhóm soạn bằng LaTeX, không có bản `.docx`.** Nhóm nộp bản PDF kèm
**toàn bộ mã nguồn LaTeX** để giảng viên biên dịch lại được — tương đương về khả năng
kiểm tra, và tránh một bản chuyển đổi tự động có thể sai lệch bảng biểu, công thức.

## Biên dịch lại

```bash
cd Tai_lieu_bo_sung/Tieu_luan_rut_gon
latexmk -pdf -interaction=nonstopmode Nhom-14-De-tai-7TT.tex
```

Cần TeX Live đầy đủ hoặc MiKTeX, có `latexmk`, pdfLaTeX và BibTeX.
Đã kiểm trên MiKTeX ngày 19/12/2026 — ra đúng 55 trang.

## Bố cục báo cáo

| Chương | Nội dung |
|---|---|
| Ch.1 | Giới thiệu, 4 RQ, **triết lý khoa học (DSR)**, 4 đóng góp C1–C4 |
| Ch.2 | Cơ sở lý thuyết, bộ từ khóa, quy trình tìm tài liệu, công trình liên quan |
| Ch.3 | Hiện trạng, nguồn gốc dữ liệu, quy trình **AS-IS / TO-BE** |
| Ch.4 | Giải pháp DOG: 4 mô-đun, **hai bản hiện thực bộ lọc**, quy trình nghiệm thu 4 chốt |
| Ch.5 | Thực nghiệm: RQ1–RQ4, bộ 182 kịch bản, **Threats to Validity** |
| Ch.6 | Trả lời từng RQ, đóng góp, hạn chế, hướng phát triển |
| Phụ lục A | Nguồn gốc 17 sự cố (phân loại **CK / GL / GL\***) |
| Phụ lục B | Mốc commit, lệnh tái lập, điều kiện môi trường |
| Phụ lục C | Phân công công việc, khai báo công cụ AI |

## Thư mục lưu trữ bản cũ

[`Tai_lieu_bo_sung/_Luu_tru_ban_cu_68_trang/`](Tai_lieu_bo_sung/_Luu_tru_ban_cu_68_trang/)
chứa **bản 68 trang cũ, nội dung đã lỗi thời** (chưa có RQ3 doanh nghiệp, còn câu
"hơn 50% developer dùng Copilot"). Giữ lại để đối chiếu lịch sử.
**Không dùng để chấm.** Xem `DOC_TRUOC_KHI_DUNG.md` trong thư mục đó.
