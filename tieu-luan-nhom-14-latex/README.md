# Báo cáo Tiểu luận Nhóm 14 — IT5440 (SOICT LaTeX Template)

Dự án LaTeX cho báo cáo tiểu luận môn **IT5440 – Nguyên lý và Kỹ thuật Phân tích Chương trình** (Lớp 2026.1, Trường CNTT&TT – ĐHBK Hà Nội), xây dựng theo chuẩn **`SOICT_DATN_Research_VIE_Template`** và gộp đầy đủ các đầu mục từ:
- `Đề cương đề tài 7 hướng ứng dụng.docx` (Đề tài 7TT: *Xây dựng Destructive Operations Guardrail (DOG) cho Coding Agent*)
- `Tiểu luận nhóm 14.docx` (Thông tin Nhóm 14, lịch phân công 4 tuần và bảng phân công vai trò chi tiết)

## Cấu trúc thư mục (chuẩn SOICT Template)

```text
tieu-luan-nhom-14-latex/
├── DoAn.tex                              # File chính (master document)
├── Bia.tex                               # Trang bìa chính
├── Bia_lot.tex                           # Trang bìa lót (có mục chữ ký GVHD)
├── Tu_viet_tat.tex                       # 11 thuật ngữ & từ viết tắt (glossaries)
├── Danh_sach_tai_lieu_tham_khao.bib      # 9 tài liệu tham khảo chuẩn IEEE [1]–[9]
├── Hinh_ve/
│   └── logo_hust.png                     # Logo ĐHBK Hà Nội
└── Chuong/                               # Tách riêng theo subfiles để làm việc nhóm
    ├── 0_1_Cam_ket.tex                   # Cam kết về tính trung thực của nội dung
    ├── 0_2_Loi_cam_on.tex                # Lời cảm ơn
    ├── 0_3_Tom_tat_noi_dung.tex          # Tóm tắt nội dung tiểu luận
    ├── 1_Gioi_thieu.tex                  # Chương 1 (1.1–1.6) — LEAD: Đào Việt Thắng | CO: Lương Nguyên
    ├── 2_Co_so_ly_thuyet.tex             # Chương 2 (2.1–2.3) — LEAD: Đoàn Đức Cương | CO: Khuất Minh Hoàng
    ├── 3_Hien_trang_cong_ty_Z.tex        # Chương 3 (3.1–3.4) — LEAD: Phạm Trung Hiếu, Cao Đức Anh
    ├── 4_Giai_phap_DOG.tex               # Chương 4 (4.1–4.6) — LEAD: Võ Việt Hoàng, Vũ Tiến Dũng | CO: Phạm Trung Hiếu, Cao Đức Anh
    ├── 5_Thuc_nghiem.tex                 # Chương 5 (5.1–5.4) — LEAD: Lương Nguyên | CO: Đào Việt Thắng
    ├── 6_Ket_luan.tex                    # Chương 6 (6.1–6.4) — LEAD: Khuất Minh Hoàng | CO: Đoàn Đức Cương
    ├── Phu_luc_A.tex                     # Phụ lục A: Danh sách đầy đủ 17 sự cố tại team sản phẩm của Viettel
    └── Phu_luc_D.tex                     # Phụ lục D: Phân công công việc Nhóm 14
```

## Hướng dẫn sử dụng trên Overleaf

1. Vào **Overleaf** $\rightarrow$ **New Project** $\rightarrow$ **Upload Project**.
2. Chọn file nén `tieu-luan-nhom-14-overleaf.zip`.
3. Trong **Menu** (góc trái trên):
   - **Compiler:** `pdfLaTeX`
   - **Main document:** `DoAn.tex`
4. Nhấn **Recompile** để xuất PDF. Vì dùng gói `subfiles`, từng thành viên có thể mở trực tiếp file chương mình phụ trách trong `Chuong/` để biên dịch riêng hoặc biên dịch tổng từ `DoAn.tex`.

## Biên dịch trực tiếp trên máy (macOS / Linux TeX Live)

```bash
pdflatex -interaction=nonstopmode DoAn.tex
bibtex DoAn
pdflatex -interaction=nonstopmode DoAn.tex
pdflatex -interaction=nonstopmode DoAn.tex
```
