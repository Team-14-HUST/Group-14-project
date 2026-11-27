# Group 14 Project — IT5440: Nguyên lý và Kỹ thuật Phân tích Chương trình

Kho lưu trữ tiểu luận của **Nhóm 14** (Lớp 2026.1, Trường CNTT&TT – ĐHBK Hà Nội).

- **Học phần:** IT5440 – Nguyên lý và Kỹ thuật Phân tích Chương trình
- **Đề tài 7TT:** *Xây dựng Destructive Operations Guardrail (DOG) cho Coding Agent*
- **Giảng viên:** PGS. TS. Huỳnh Quyết Thắng
- **Nhóm trưởng:** Phạm Trung Hiếu (danh sách thành viên và phân công: Phụ lục B của báo cáo)

---

## Cấu trúc thư mục

Theo yêu cầu của giảng viên, repo gồm 4 thư mục chính:

```text
Group-14-project/
├── Reference/                      # Tài liệu tham khảo (PDF)
├── Code/                           # Mã nguồn đã triển khai
│   ├── dog/                        #   Mã nguồn prototype DOG
│   └── tests/                      #   Kiểm thử
├── Paper/                          # Báo cáo tiểu luận và tài liệu làm việc
│   ├── Tiểu luận nhóm 14 CNTT_Final.pdf
│   ├── Báo cáo tóm tắt.docx
│   └── Du_lieu_va_Minh_chung_lam_viec/
│       ├── tieu-luan-nhom-14-latex/    # Mã nguồn LaTeX của báo cáo
│       ├── System design/              # Tài liệu thiết kế, tóm tắt giải pháp
│       ├── Kiểm thử trên mã nguồn mở/  # Kết quả đánh giá RedCode-Exec
│       └── (đề cương, hướng dẫn, nhận xét của thầy)
├── Presentation/                   # Slide báo cáo các tuần
└── README.md
```

### 1. `Reference/` — Tài liệu tham khảo

Các bài báo (PDF) nhóm đã tải về, nghiên cứu và sử dụng:

| Tệp | Nội dung |
| --- | --- |
| `2411.07781v1.pdf` | RedCode: Risky Code Execution and Generation Benchmark for Code Agents |
| `2605.30777v3.pdf` | What Breaks When LLMs Code? Characterizing Operational Safety Failures of Agentic Code Assistants |
| `2610.30725v1.pdf` | From Natural Language to Verified C: Verification-Guided Generation with ACSL |
| `2610.32053v1.pdf` | Are LLM-Generated Formal Specifications Faithful to Their Requirements? |
| `research question.md` | Tổng hợp động lực nghiên cứu và câu hỏi nghiên cứu của đề tài |

### 2. `Code/` — Mã nguồn

- `Code/dog/` — mã nguồn prototype DOG (chính sách lọc lệnh `policy.py`, truy vết nguồn gốc kết quả `provenance.py`, chạy thực nghiệm `experiment.py`, demo với Codex `codex_demo.py` và demo trên repo `repo_demo.py`).
- `Code/tests/` — các tệp kiểm thử (`test_dog.py`, `test_tv8_ch4.py`).

### 3. `Paper/` — Báo cáo tiểu luận

- `Tiểu luận nhóm 14 CNTT_Final.pdf` — bản báo cáo tiểu luận hoàn chỉnh (PDF).
- `Báo cáo tóm tắt.docx` — bản báo cáo tóm tắt.
- `Du_lieu_va_Minh_chung_lam_viec/` — dữ liệu và minh chứng quá trình làm việc:
  - `tieu-luan-nhom-14-latex/` — mã nguồn LaTeX: tệp chính `Nhom-14-De-tai-7TT.tex`, các chương trong `Chuong/` (Chương 1–6, Phụ lục A, B), hình vẽ trong `Hinh_ve/`, tài liệu tham khảo `Danh_sach_tai_lieu_tham_khao.bib`.
  - `System design/` — `Thiết kế tổng thể.md`, `Tổng hợp 3 bài báo nền tảng.md`, `Tom_tat_giai_phap_DOG.md`.
  - `Kiểm thử trên mã nguồn mở/` — kết quả đánh giá RedCode-Exec.
  - `Đề cương đề tài 7 hướng TT.docx`, `HuongDanTieuLuan 2026.pdf`, `Nhận xét nhóm 14 của thầy.docx`.

### 4. `Presentation/` — Trình bày

Slide báo cáo theo tuần:

- `Slide báo cáo 18-11-2026_Nhóm 14 CNTT.pptx`
- `Slide báo cáo 25-11-2026_Nhóm 14 CNTT.pptx`

---

## Biên dịch báo cáo LaTeX

Cần bộ LaTeX có `latexmk`, pdfLaTeX và BibTeX/Biber (TeX Live đầy đủ hoặc MiKTeX). Chạy trong thư mục chứa mã nguồn LaTeX:

```bash
cd Paper/Du_lieu_va_Minh_chung_lam_viec/tieu-luan-nhom-14-latex
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=.latex-build Nhom-14-De-tai-7TT.tex
```

PDF đầu ra nằm trong `.latex-build/`. Bản PDF cuối cùng đã có sẵn tại `Paper/Tiểu luận nhóm 14 CNTT_Final.pdf`.

---

## Tóm tắt đề tài

DOG kiểm soát các lệnh Bash mà coding agent (Codex CLI) gửi qua công cụ MCP: **tiền kiểm** lệnh trước khi chạy, **đối chiếu trạng thái tệp** trước/sau khi thực thi, và **hoàn tác (rollback)** khi phát hiện vi phạm. Chi tiết xem `Paper/Du_lieu_va_Minh_chung_lam_viec/System design/Tom_tat_giai_phap_DOG.md` và Chương 4–5 của báo cáo.