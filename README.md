# Group 14 Project — IT5440 (Nguyên lý và Kỹ thuật Phân tích Chương trình)

Kho lưu trữ bài tập lớn / tiểu luận môn **IT5440 – Nguyên lý và Kỹ thuật Phân tích Chương trình** (Lớp 2026.1, Trường CNTT&TT – ĐHBK Hà Nội) của **Nhóm 14**.

- **Đề tài 7TT:** *Xây dựng Destructive Operations Guardrail (DOG) cho Coding Agent*
- **Giảng viên hướng dẫn:** PGS. TS. Huỳnh Quyết Thắng

---

## DOG cho coding agent

DOG là gói Python `dog-prototype` phiên bản `0.1.0`. Gói cung cấp CLI `dog` và đóng kèm bộ 50 kịch bản kiểm thử. Nhánh `main` chỉ chứa một phần mã prototype. Lệnh dưới đây cài từ commit có đủ cấu hình đóng gói và mã nguồn của DOG.

### Cài gói DOG trên máy

Cần Python 3.11 trở lên, Git, `uv` và quyền đọc kho GitHub Nhóm 14. Chạy bước này một lần trên mỗi máy. Nếu máy đã có CLI, kiểm tra bằng `dog --help`.

```bash
uv tool install 'git+https://github.com/doanduccuong/Group-14-project.git@6f68f62306e5ad36d95c2a39f775630eee96b4fb#subdirectory=dog-prototype'
dog --help
```

### Bật DOG trong project dùng Codex

Bật Docker trước khi chạy `dog install`. Tải image mặc định `python:3.12-slim-bookworm`. Nếu project cần công cụ khác, chọn image đã có trên máy với `dog install . --image <tên-image>`.

```bash
docker pull python:3.12-slim-bookworm
cd /duong/dan/toi/project-git
dog install .
codex
```

`dog install .` tạo `.codex/config.toml` để Codex gọi DOG qua MCP và in đường dẫn nhật ký. Trình cài đặt từ chối ghi đè cấu hình Codex đã có. Luồng tích hợp này dùng chính sách `development` mặc định. Dùng `dog install --help` để xem tùy chọn chính sách và phạm vi ghi.

### Chạy bộ kịch bản

Với Docker đang chạy và image mặc định đã tải, dùng `dog benchmark --repeat 3` để chạy ba vòng trên bộ kịch bản đi kèm gói. Dùng `dog benchmark --help` để chọn thư mục kết quả. Gói tại commit trên cho phép chạy lại bộ thử, còn các số trong báo cáo phản ánh phiên bản và cấu hình của lần đo được mô tả ở Chương 5. Nhật ký gốc trong `dog-prototype/artifacts/` được lưu cục bộ và Git bỏ qua thư mục này.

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

- [`.vscode/settings.json`](.vscode/settings.json) — Cấu hình LaTeX Workshop.
- [`tieu-luan-nhom-14-latex/`](tieu-luan-nhom-14-latex/) — Mã nguồn báo cáo, với tệp chính `Nhom-14-De-tai-7TT.tex` và bảng phân công ở Phụ lục B.
- [`outputs/`](outputs/) — PDF báo cáo và PowerPoint trình bày.
- [`dog-prototype/`](dog-prototype/) — Mã thử nghiệm và kiểm thử được lưu trên `main`. Xem phần cài DOG để lấy gói hoàn chỉnh.
- [`Đề_cương_đề_tài_7_hướng_ứng_dụng.docx`](<Đề_cương_đề_tài_7_hướng_ứng_dụng.docx>) — Đề cương chi tiết Đề tài 7TT.
- [`NhanxetNhm14.docx`](NhanxetNhm14.docx) — Nhận xét về báo cáo Nhóm 14.
- [`Tom_tat_giai_phap_DOG.md`](Tom_tat_giai_phap_DOG.md) — Tóm tắt prototype và cách tích hợp với Codex.
- [`Thiết kế tổng thể.md`](<Thiết kế tổng thể.md>) và [`Tổng hợp 3 bài báo nền tảng.md`](<Tổng hợp 3 bài báo nền tảng.md>) — Tài liệu thiết kế và tổng hợp nghiên cứu.
- [`Detai7.Chapter15/`](Detai7.Chapter15/) — Ba bài báo nền tảng.
- `SOICT_DATN_Research_VIE_Template/` — Template LaTeX gốc của Trường CNTT&TT (SoICT).
