# Figures — Hình và dữ liệu tái tạo

Nhóm 14 · Đề tài 7TT · IT5440

## Hình trong báo cáo

| Hình | Nội dung | Nguồn | Tái tạo |
|---|---|---|---|
| Hình 3.1 | Quy trình AS-IS và TO-BE | Vẽ bằng TikZ **trong chính mã nguồn LaTeX** | ✅ Biên dịch lại báo cáo. Mã: `Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/3_Hien_trang.tex`. Mô tả: [`../../Industrial_Evaluation/AS-IS/`](../../Industrial_Evaluation/AS-IS/), [`TO-BE/`](../../Industrial_Evaluation/TO-BE/) |
| Hình 5.x | Nhật ký DOG xác nhận hoàn tác trên MarkupSafe | **Ảnh chụp màn hình** `markupsafe-dog-audit-rollback.png` | ⚠️ Ảnh chụp, không sinh lại được bằng chương trình |
| Hình phụ lục | `itsdangerous` issue #126, repo @ `1a9b8d1` | Ảnh chụp màn hình | ⚠️ Ảnh chụp |

Tệp ảnh: `Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Hinh_ve/`.

## ⚠ Hạn chế

Ba hình trong báo cáo là **ảnh chụp màn hình**, không sinh ra từ chương trình, nên không
tái tạo được tự động. Chúng là **minh họa**, không phải nguồn của con số nào: mọi số
liệu trong báo cáo đều đọc từ tệp JSON, không đọc từ hình.

Các **bảng** thì tái tạo được: [`../tables/`](../tables/) sinh tự động bằng
`python Code/scripts/make_tables.py`.
