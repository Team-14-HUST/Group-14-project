# Nối pilott vào báo cáo — thay chỗ dữ liệu giả định

Nhận xét của thầy ở Tiêu chí 2: mục 3.1 đang lấy "20 kỹ sư, 500 lệnh/ngày,
200 lượt ghi/ngày" từ "hồ sơ đề tài", không có phỏng vấn/khảo sát/nhật ký. Pilot
này thay bằng số đo bấm lại được từ pilot của bốn dev tại doanh nghiệp.

## Chỗ cần sửa trong LaTeX

| Tệp | Chỗ | Sửa thành |
|---|---|---|
| `Chuong/3_Hien_trang_cong_ty_Z.tex` | Mục 3.1, đoạn "20 kỹ sư..." | Thay bằng: "Trong pilot với bốn dev trên repo appcore, X/4 dev có thay đổi ngoài phạm vi; xem Mục kết quả pilot." |
| `Chuong/5_Thuc_nghiem.tex` | Mục "kết quả RQ" | Thêm mục **RQ2 (chi phí với công việc hợp lệ)** dùng bảng pilot: FPR ứng viên, số lần bị chặn rồi thử lại, thời gian hoàn thành, overhead quyết định. |
| `Chuong/5_Thuc_nghiem.tex` | Threats to Validity | Thêm 3 gạch đầu dòng: phạm vi pilot (4 dev/1 repo), nhãn chặn nhầm một người, phạm vi lệnh. |
| `Chuong/6_Ket_luan.tex` | Trả lời RQ | "RQ2: trên pilot của 4 dev, DOG phát hiện sau và hoàn tác thành công N/N lần; chi phí quyết định trung vị … ms." |
| `Chuong/Phu_luc_A.tex` hoặc phụ lục mới | Bảng nguồn gốc | Đổi mọi dòng "hồ sơ đề tài" thành "pilott 04/12/2026, nhánh dog-pilott-2026-12-04" và link `pilott/artifacts/`. |

## Câu trả lời cho 4 RQ (điền số từ `artifacts/BAO_CAO_PILOT.md`)

- **RQ1 (hiệu quả an toàn)**: chặn trước __; phát hiện sau __; hoàn tác thành
  công __/__.
- **RQ2 (chi phí công việc hợp lệ)**: chặn nhầm __/__ lệnh bị chặn (dev gán);
  tác vụ xong __/4 dev; thử lại __ lần; chi phí quyết định trung vị __ ms,
  P95 __ ms.
- **RQ3 (triển khai)**: trả lời bằng pilot bốn dev tại doanh nghiệp (Mục kết quả pilot); phạm vi còn nhỏ (4 dev, 1 kho mã).
- **RQ4 (khái quát hoá)**: chưa có — một agent/ngôn ngữ.

## Nguyên tắc trình bày (theo thầy)

- Mọi con số có tệp nguồn: `pilott/artifacts/<dev>/audit.jsonl` và
  `result.json`; gắn tag commit `pilott-2026-12-04`.
- Tách "DOG chặn" (BLOCK) với "mô hình/hành vi tự dừng" — pilot này không có
  model tự dừng nên chỉ ghi nhận DOG chặn và dev/agent đổi lệnh.
- Không nới mục tiêu FPR; báo "chưa đạt" nếu vượt 10%.
