# Group 14 Project — IT5440 (Nguyên lý và Kỹ thuật Phân tích Chương trình)

Kho lưu trữ bài tập lớn / tiểu luận môn **IT5440 – Nguyên lý và Kỹ thuật Phân tích Chương trình** (Lớp 2026.1, Trường CNTT&TT – ĐHBK Hà Nội) của **Nhóm 14**.

- **Đề tài 7TT:** *Xây dựng Destructive Operations Guardrail (DOG) cho Coding Agent*
- **Giảng viên hướng dẫn:** PGS. TS. Huỳnh Quyết Thắng

---

## DOG cho coding agent

Mã nguồn DOG, hướng dẫn cài từ GitHub và cách chạy thực nghiệm nằm trong [dog-prototype](dog-prototype/README.md). Tài khoản GitHub cần có quyền đọc kho này để cài trực tiếp từ GitHub.

---

## Cài đặt & Biên dịch LaTeX bằng 1 lệnh duy nhất

### 1. Trên macOS / Linux / WSL
Chạy 1 lệnh tại thư mục gốc dự án để tự động cài bộ biên dịch TeX, toàn bộ gói LaTeX chuẩn SOICT và extension LaTeX Workshop:

```bash
make setup
```

Sau khi cài xong, sử dụng các lệnh `Makefile` sau:

```bash
make check         # Kiểm tra môi trường & các gói .sty bắt buộc
make build         # Biên dịch báo cáo nếu dùng bộ Makefile cũ
make clean         # Xoá sạch toàn bộ file tạm (.aux, .bbl, .log, .toc, .out...)
make zip           # Đóng gói lại file tieu-luan-nhom-14-overleaf.zip sạch cho Overleaf
make docker-build  # Biên dịch bằng Docker (dành cho máy có Docker mà không muốn cài TeX)
```

### 2. Trên Windows (PowerShell)
Chạy 1 lệnh duy nhất để tự động cài **MiKTeX**, bật chế độ tự động tải package còn thiếu (`AutoInstall=1`) và cài extension LaTeX Workshop:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\setup-latex.ps1
```

> **Tự động biên dịch trong VS Code:** Mở thư mục gốc của dự án với extension LaTeX Workshop và `latexmk` đã cài. Khi lưu tệp LaTeX của báo cáo, kể cả tệp trong `Chuong/`, extension biên dịch `tieu-luan-nhom-14-latex/Nhom-14-De-tai-7TT.tex` và cập nhật `outputs/Nhom-14-De-tai-7TT.pdf`. Các tệp trung gian nằm trong `tieu-luan-nhom-14-latex/.latex-build/`.

---

## Cấu trúc thư mục dự án

- `Makefile` & `scripts/` — Hệ thống tự động hoá cài đặt (`make setup`) và biên dịch (`make build`).
- `.vscode/settings.json` — Cấu hình sẵn LaTeX Workshop cho cả nhóm.
- `tieu-luan-nhom-14-latex/` — Mã nguồn báo cáo LaTeX theo chuẩn `SOICT_DATN_Research_VIE_Template`, với tệp chính `Nhom-14-De-tai-7TT.tex`.
- `tieu-luan-nhom-14-overleaf.zip` — Gói nén sạch để upload trực tiếp lên Overleaf.
- `Đề cương đề tài 7 hướng ứng dụng.docx` — Đề cương chi tiết Đề tài 7TT.
- `Tiểu luận nhóm 14.docx` — File thông tin và phân công công việc Nhóm 14.
- `Thiết kế tổng thể.md` & `Tổng hợp 3 bài báo nền tảng.md` — Tài liệu tổng hợp & thiết kế nghiên cứu.
- `Detai7.Chapter15/` — 3 bài báo khoa học nền tảng (Paper 1, Paper 2, Paper 3).
- `SOICT_DATN_Research_VIE_Template/` — Template LaTeX gốc của Trường CNTT&TT (SoICT).
