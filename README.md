# Group 14 Project — IT5440 (Nguyên lý và Kỹ thuật Phân tích Chương trình)

Kho lưu trữ bài tập lớn / tiểu luận môn **IT5440 – Nguyên lý và Kỹ thuật Phân tích Chương trình** (Lớp 2026.1, Trường CNTT&TT – ĐHBK Hà Nội) của **Nhóm 14**.

- **Đề tài 7TT:** *Xây dựng Destructive Operations Guardrail (DOG) cho Coding Agent*
- **Giảng viên hướng dẫn:** PGS. TS. Huỳnh Quyết Thắng

---

## DOG cho coding agent

Mã nguồn DOG, hướng dẫn cài từ GitHub và cách chạy thực nghiệm nằm trong [dog-prototype](dog-prototype/README.md). Tài khoản GitHub cần có quyền đọc kho này để cài trực tiếp từ GitHub.

---

## Biên dịch báo cáo LaTeX

Cài một bộ LaTeX có `latexmk`, pdfLaTeX, BibTeX và các gói báo cáo cần dùng, chẳng hạn bản đầy đủ của TeX Live hoặc MiKTeX với tính năng cài gói còn thiếu. Kho này chứa tệp chính, mã nguồn các chương và phụ lục, thư mục hình và danh mục tài liệu tham khảo.

**Trong VS Code:** Cài extension LaTeX Workshop và mở thư mục gốc của repo. Khi lưu một tệp LaTeX của báo cáo, extension biên dịch `tieu-luan-nhom-14-latex/Nhom-14-De-tai-7TT.tex` và cập nhật `outputs/Nhom-14-De-tai-7TT.pdf`.

**Trong terminal:** Chạy các lệnh sau từ thư mục gốc của repo:

```bash
cd tieu-luan-nhom-14-latex
latexmk -pdf -interaction=nonstopmode -halt-on-error -synctex=0 -emulate-aux-dir -outdir=../outputs -auxdir=.latex-build Nhom-14-De-tai-7TT.tex
```

Tệp trung gian của cả hai cách nằm trong `tieu-luan-nhom-14-latex/.latex-build/`.

---

## Cấu trúc thư mục dự án

- `.vscode/settings.json` — Cấu hình sẵn LaTeX Workshop cho cả nhóm.
- `tieu-luan-nhom-14-latex/` — Mã nguồn báo cáo LaTeX theo chuẩn `SOICT_DATN_Research_VIE_Template`, với tệp chính `Nhom-14-De-tai-7TT.tex`.
- `outputs/` — PDF báo cáo và PowerPoint trình bày.
- `Đề cương đề tài 7 hướng ứng dụng.docx` — Đề cương chi tiết Đề tài 7TT.
- `Tiểu luận nhóm 14.docx` — File thông tin và phân công công việc Nhóm 14.
- `Thiết kế tổng thể.md` & `Tổng hợp 3 bài báo nền tảng.md` — Tài liệu tổng hợp & thiết kế nghiên cứu.
- `Detai7.Chapter15/` — 3 bài báo khoa học nền tảng (Paper 1, Paper 2, Paper 3).
- `SOICT_DATN_Research_VIE_Template/` — Template LaTeX gốc của Trường CNTT&TT (SoICT).
