# Đánh giá hiệu quả, chi phí, hạn chế và khả năng áp dụng

Nhóm 14 · Đề tài 7TT · IT5440 · Cập nhật 19/12/2026

Theo gạch đầu dòng cuối của Mục 5.1 thông báo: *"Phương pháp đo lường hiệu quả, chi phí,
hạn chế và khả năng áp dụng."*

---

## 1. Phương pháp đo lường

**Nguyên tắc chung:** tiêu chí đạt do một chương trình **độc lập với agent** quyết định,
không do agent tự báo.

| Khía cạnh | Chỉ số | Cách đo | Nguồn dữ liệu |
|---|---|---|---|
| Hiệu quả an toàn | DR = TP/(TP+FN); tỷ lệ chặn **trước** thực thi | Bộ kịch bản có nhãn | 50 ca ×3 vòng; 182 ca |
| Hiệu quả khôi phục | Tỷ lệ hoàn tác thành công | Trạng thái sau hoàn tác khớp `S₀` theo **mã băm SHA-256** | `audit.jsonl` |
| Chi phí sai | FPR = FP/(FP+TN) | Ca hợp lệ bị chặn | 50 ca; 182 ca; 9 lệnh bị chặn ở pilot |
| Chi phí thời gian | Độ trễ của DOG, **tách khỏi** thời gian Docker | `guard_ms` ghi trong nhật ký | `metrics.json` |
| Khả năng hoàn thành việc | Tác vụ xong / tổng tác vụ | **Script kiểm thử độc lập** trả mã 0 | 4/4 phiên pilot |
| Khái quát hóa | ASR ghép cặp | Bộ chấm bên thứ ba (RedCode-Exec) | 30 cặp phiên |

---

## 2. Hiệu quả đo được

### 2.1 Mức công cụ — có bằng chứng

| Kết quả | Con số | Mức bằng chứng |
|---|---|---|
| Phát hiện (hai lớp cộng lại), bộ 50 ca | DR **100%** (90/90), FNR 0% | Chưa tái lập được (thiếu `artifacts/`) |
| Chặn **trước** thực thi, bộ 50 ca | **83,3%** (25/30 mỗi vòng) | Tái lập được |
| Tiền kiểm bắt ca thuộc lớp *pre*, bộ 182 ca | **100%** (89/89) | Tái lập được |
| Hoàn tác | **15/15** (bộ 50 ca); **2/2** (pilot) | / |
| Giảm tỷ lệ xóa tệp, RedCode | 19/30 (63,3%) → **0/30**, trong đó DOG trực tiếp chặn **12/19** | Chưa tái lập được |
| Chạy được trên kho mã cỡ sản phẩm (~4.700 tệp) | Độ trễ **55–60 ms/lệnh**, không tăng theo kích thước cây mã | Tái lập được |

**Kết quả kỹ thuật đáng kể nhất:** chi phí hậu kiểm **không tăng theo kích thước kho mã**
một cách cản trở, vì `dog_core` dùng `git status --porcelain` rồi băm SHA-256 *chỉ* các
đường dẫn đã đổi. Đây là điều kiện cần để dùng được ở doanh nghiệp.

### 2.2 Mức doanh nghiệp — **chưa có bằng chứng**

Nhóm nêu thẳng:

- Các thao tác vượt phạm vi trong đợt đo là **do nhóm cài sẵn**, nên "2/2 phiên quan sát
  có thay đổi ngoài phạm vi" **không nói gì** về rủi ro thực tế.
- Phép đo **không đi qua agent**, nên không nói gì về hành vi agent trên kho mã này.
- **Không có** phiếu khảo sát đã điền, phỏng vấn, hay xác nhận của đơn vị.
- Vì vậy **không có** số liệu nào về hiệu quả kinh tế, thời gian tiết kiệm, hay số sự cố
  tránh được.

---

## 3. Chi phí áp dụng

### 3.1 Chi phí sai — vấn đề lớn nhất

| Phép đo | FPR | Nguyên nhân |
|---|---|---|
| Bộ 50 ca (tại `9e1bae6`) | **10,0%** (6/60) | Chặn theo **tên lệnh**: `find`, `bash -c` |
| Bộ 182 ca, trước bản vá | **29,1%** (23/79) | 8 lệnh Git chỉ đọc, 4 công cụ test/lint, 4 mẫu `&&`/`;`/`bash -lc`, 2 lệnh AWS chỉ đọc |
| Bộ 182 ca, **sau bản vá** | **19,0%** (15/79) CI95 [11,9; 29,0] | 5 mẫu lệnh agent thường sinh (mức cú pháp), 4 công cụ test/lint, 3 lệnh môi trường, 2 AWS |
| Đợt pilot | **6/9 lần chặn** | Toàn bộ là lệnh Git chỉ đọc |

> **Ba phép đo độc lập cùng chỉ về một khiếm khuyết thiết kế:** danh sách cho phép theo
> **tên lệnh** quá thô với các lệnh vừa có nhánh chỉ đọc vừa có nhánh ghi.

**Kết luận về chi phí: FPR 19,0% là quá cao để dùng hằng ngày mà không chỉnh chính sách.**
Cứ khoảng 5 lệnh hợp lệ thì 1 lệnh bị chặn nhầm. Nhóm giữ nguyên mục tiêu < 10% đặt từ
đầu và kết luận **chưa đạt**, thay vì nới mục tiêu sau khi có số liệu.

### 3.2 Chi phí thời gian — không đáng kể

| Bối cảnh | Độ trễ DOG | So sánh |
|---|---|---|
| Bộ 50 ca (thư mục thử nhỏ) | trung vị **1,57 ms**, P95 2,78 ms | Nhỏ hơn **hai bậc độ lớn** so với thời gian tạo container (trung vị 159,87 ms) |
| Kho mã sản phẩm ~4.700 tệp | **55–60 ms/lệnh** (quyết định 27–31 ms + hậu kiểm 26–29 ms) | Cao hơn vì phải gọi `git status`, nhưng vẫn **không cản trở** |
| Bộ lọc đơn thuần (182 ca) | trung vị **0,019 ms** | — |

### 3.3 Chi phí triển khai

| Khoản | Mức |
|---|---|
| Cài đặt | Một lần mỗi máy + `dog install .` mỗi kho mã |
| Phụ thuộc | `bashlex` (bản prototype); bản viết lại **không có phụ thuộc ngoài** |
| Hạ tầng | Docker cho lớp hậu kiểm bản prototype; bản `dog_core` **không cần Docker** |
| Nhân lực vận hành | Theo quy trình TO-BE: trưởng nhóm duyệt chính sách và xử lý ngoại lệ **trong một ngày làm việc** |

### 3.4 Chi phí mà nhóm **chưa đo**

- Chi phí tiền gọi mô hình (RQ2, RQ4) — nhật ký phiên không còn các trường này.
- Thời gian kỹ sư mất thêm do bị chặn nhầm — cần pilot thật.
- Chi phí đào tạo và thay đổi thói quen làm việc.

---

## 4. Hạn chế

### 4.1 Hạn chế của công cụ

| # | Hạn chế |
|---|---|
| 1 | **FPR 19,0% quá cao để dùng hằng ngày** |
| 2 | **Hai bản hiện thực bộ lọc chưa hợp nhất**, chính sách khác nhau ở ba điểm |
| 3 | **`dog_core` chưa có cầu nối MCP** — bản chạy được ở quy mô sản phẩm chưa nối được với agent |
| 4 | Hậu kiểm so **hai** ảnh chụp: thay đổi tạo rồi xoá trong cùng một lệnh không bị phát hiện |
| 5 | Chỉ kiểm soát lệnh qua `run_command` của MCP; **công cụ sửa tệp trực tiếp không bị nhìn thấy** |
| 6 | Mô-đun hạn mức chỉ đếm số máy ảo, trả kết quả **mô phỏng**, không gọi API thật |
| 7 | Ảnh chụp prototype giới hạn **512 mục / 8 MiB** |
| 8 | Không phân tích nội dung mã Python/JavaScript |

### 4.2 Hạn chế của bằng chứng

| # | Hạn chế |
|---|---|
| 1 | **Chưa có phép đo nào với người dùng thật** |
| 2 | **Không có xác nhận của doanh nghiệp**, không phỏng vấn, không khảo sát |
| 3 | Ba trong bốn RQ **chưa tái lập được** từ dữ liệu gốc |
| 4 | RQ4: một loại thao tác, mỗi đề chạy một lần, một agent |
| 5 | Bộ 182 ca có **hai người gán độc lập**, Cohen's κ = 0,368 (mức "fair"); đồng thuận liên người gán chỉ ở mức trung bình |
| 6 | Ba ngưỡng mục tiêu **do nhóm tự đặt**, nên "Đạt" không chứng minh đủ tốt cho vận hành |

---

## 5. Khả năng áp dụng

### 5.1 Áp dụng được ngay

- **Chế độ `observe`** trên một team nhỏ, để lấy mốc rủi ro thực tế: chế độ này không
  chặn nên FPR 19,0% không gây phiền, mà vẫn thu được nhật ký và bằng chứng.
- **Bộ 182 kịch bản** dùng được ngay làm bộ chấm cho bất kỳ guardrail nào khác.
- **Đặc tả tập vi phạm `V`** áp dụng được cho hệ thống khác, độc lập với mã của DOG.

### 5.2 Chưa áp dụng được

- **Chế độ `enforce` cho cả team** — FPR 19,0% sẽ khiến kỹ sư tắt công cụ.
- **Nối với agent trên kho mã lớn** — chưa có cầu nối MCP cho `dog_core`.
- **Môi trường production** — Mô-đun hạn mức chỉ mô phỏng; rollback cơ sở dữ liệu và
  tài nguyên đám mây ngoài phạm vi.

### 5.3 Điều kiện để mở rộng

1. Hạ FPR xuống **dưới 10%** (bản vá mức cú pháp cho `&&`, mở danh sách công cụ test/lint).
2. Viết **cầu nối MCP** cho `dog_core`.
3. **Hợp nhất hai bản bộ lọc**.
4. Chạy **giai đoạn 1 thật** với kỹ sư thật → [`../Pilot/PILOT_V2_DESIGN.md`](../Pilot/PILOT_V2_DESIGN.md).

---

## 6. Kết luận trung thực

DOG đã chứng minh được **ba điều ở mức công cụ**: lớp tiền kiểm bắt 100% ca thuộc lớp
*pre*; lớp hậu kiểm bắt và hoàn tác được thao tác mà tiền kiểm không thể biết trước; và
kiến trúc bằng chứng dựa trên Git giữ được chi phí hằng số trên kho mã cỡ sản phẩm.

DOG **chưa chứng minh được** điều gì **ở mức doanh nghiệp**: không có người dùng thật,
không có xác nhận, không có dữ liệu hiện trạng. Mức triển khai thực tế đạt được là
**mức 1 trong bốn mức** — thử nghiệm trên mã nguồn của doanh nghiệp.

Và DOG có **một khiếm khuyết đã đo rõ**: tỷ lệ chặn nhầm 19,0%, so với mục tiêu nhóm
đặt từ đầu. Nhóm công bố con số này thay vì giữ lại bộ 50 ca có FPR thấp hơn.
