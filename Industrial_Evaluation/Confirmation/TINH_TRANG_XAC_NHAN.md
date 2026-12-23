# Tình trạng xác nhận của doanh nghiệp — BÁO CÁO CỦA NHÓM TRƯỞNG

**Gửi:** PGS. TS. Huỳnh Quyết Thắng — giảng viên phụ trách học phần IT5440
**Người báo cáo:** Phạm Trung Hiếu, nhóm trưởng Nhóm 14, MSHV 20251065M
**Ngày:** 19/12/2026 · cập nhật 23/12/2026 sau nhận xét lần 3
**Căn cứ:** Mục 5.2 của thông báo — *"Trường hợp chưa hoàn thành thủ tục xác nhận đúng
thời hạn, nhóm trưởng phải báo cáo rõ tình trạng, những nội dung đã thực hiện và minh
chứng hiện có để giảng viên xem xét."*

---

## 1. Tình trạng

**Nhóm chưa có văn bản xác nhận của doanh nghiệp, và dự kiến không kịp hoàn thành
trước hạn 23h00 Thứ Tư 23/12/2026.**

Nhóm báo cáo thẳng điều này thay vì nộp một văn bản không đủ căn cứ.

## 2. Những nội dung đã thực hiện

| # | Nội dung | Minh chứng |
|---|---|---|
| 1 | Chạy DOG thật trên kho mã của đơn vị phối hợp (`appcore` @ `ba4cb92`, ~4.700 tệp), trong Git worktree riêng, không chạm nhánh chính | [`../../Code/pilot/artifacts/`](../../Code/pilot/artifacts/) — 4 tệp `audit.jsonl`, 100 lệnh, có mã băm trạng thái trước–sau từng lệnh |
| 2 | Chọn và xác nhận độc lập **bốn lỗi có thật** tại commit đó làm bài toán thử nghiệm | [`../Pilot/BON_TAC_VU.md`](../Pilot/BON_TAC_VU.md) |
| 3 | Đo được hành vi và chi phí của công cụ ở quy mô sản phẩm | [`../Evaluation/DANH_GIA_HIEU_QUA.md`](../Evaluation/DANH_GIA_HIEU_QUA.md) |
| 4 | Lập quy trình AS-IS và TO-BE có phân vai và điều kiện chuyển bước | [`../AS-IS/`](../AS-IS/), [`../TO-BE/`](../TO-BE/) |
| 5 | Soạn phiếu khảo sát Likert và bộ câu hỏi phỏng vấn | [`../Survey/`](../Survey/) |
| 6 | Soạn **đơn đề nghị xác nhận** theo đúng 6 nội dung Mục 5.2 yêu cầu | [`DON_DE_NGHI_XAC_NHAN.md`](DON_DE_NGHI_XAC_NHAN.md) |
| 7 | Khai báo rõ `appcore` là bản fork nội bộ của `BerriAI/litellm` 1.79.1 (MIT), và chỉ ra đường tái lập trên tag công khai `v1.79.1-stable` | Mục 5.4.1 của báo cáo |

## 3. Những nội dung chưa thực hiện, và lý do

| # | Chưa thực hiện | Lý do |
|---|---|---|
| 1 | Xin chữ ký hoặc dấu xác nhận của người có trách nhiệm tại đơn vị — **lý do dưới đây không còn áp dụng sau nhận xét lần 3; xem Mục 4, ý 3 và Mục 4.1** | Đợt đo đã thực hiện là một **phép thử kỹ thuật phát lại chuỗi lệnh soạn sẵn**, không có kỹ sư nào của đơn vị trực tiếp tham gia thao tác. Nhóm đánh giá rằng **chưa đủ căn cứ** để đề nghị đơn vị xác nhận các nội dung mà Mục 5.2 yêu cầu — cụ thể là *"kết quả và nhận xét của đơn vị phối hợp về khả năng ứng dụng"*. Xin một xác nhận cho việc chưa làm sẽ lặp lại đúng vấn đề mà thầy đã chỉ ra ở nhận xét lần 2 |
| 2 | Phỏng vấn và khảo sát kỹ sư của đơn vị | Chưa thu xếp được thời gian của họ trước hạn nộp |
| 3 | Pilot thật với agent và người dùng | Cần cầu nối MCP cho `dog_core` (chưa viết) và cần FPR dưới 10% (hiện 19,0%) |

## 4. Đề nghị

Nhóm trưởng xin được giảng viên xem xét theo hướng:

1. **Đánh giá phần đã làm đúng ở mức bằng chứng của nó** — mức 1 trong bốn mức triển
   khai: *thử nghiệm trên dữ liệu và mã nguồn của doanh nghiệp*. Báo cáo không phát biểu
   gì vượt mức này.
2. **Ghi nhận việc nhóm chủ động không lấp khoảng trống bằng số liệu thay thế.** Bản lần
   1 có số liệu không truy nguyên được; bản lần 2 thay bằng số đo từ chuỗi lệnh cài sẵn;
   bản hiện tại **để trống phần hiện trạng** và nêu rõ lý do.
3. **Nhận xét lần 3 (23/12/2026) đã trả lời điểm này: gửi đơn ngay trong ngày, ở phạm
   vi hẹp.** Đơn đã được sửa theo đúng hướng đó: phần đầu của
   [`DON_DE_NGHI_XAC_NHAN.md`](DON_DE_NGHI_XAC_NHAN.md) nay có khối **xác nhận tối thiểu**
   gồm đúng hai dòng — đơn vị cho phép chạy công cụ trên kho mã, và khoảng thời gian được
   phép — kèm câu nói rõ **không** đề nghị đơn vị nhận xét về hiệu quả ứng dụng. Các mục 4
   và 5 đã được đánh dấu **tuỳ chọn**. Như vậy lý do ở bảng Mục 3, dòng 1 không còn áp dụng.

## 4.1 Nhật ký gửi đơn

| Mục | Nội dung |
|---|---|
| Ngày gửi | …… / …… / 2026 *(nhóm trưởng điền khi gửi)* |
| Gửi cho | ………………………… — chức vụ ………………………… |
| Hình thức | ☐ Thư điện tử công vụ ☐ Văn bản giấy ☐ Kênh nội bộ của đơn vị |
| Minh chứng đã gửi | ………………………… *(ảnh chụp thư hoặc số văn bản đến)* |
| Trạng thái | ☐ Chưa có trả lời ☐ Đã có trả lời, chưa ký ☐ Đã xác nhận |
| Ngày cập nhật trạng thái | …… / …… / 2026 |

> **Chưa gửi tính đến 23/12/2026.** Việc gửi đơn và điền bảng trên thuộc trách nhiệm nhóm
> trưởng; nếu đến hạn nộp chưa có trả lời thì vẫn nộp tệp này kèm ngày gửi và trạng thái.

## 5. Cam kết

Mọi nội dung nêu trong báo cáo này đều kiểm tra được từ kho mã. Nhóm không có tài liệu
mật nào gửi riêng, và không đưa khóa API, thông tin đăng nhập, dữ liệu cá nhân hay mã
nguồn nội bộ của đơn vị lên kho công khai.

*Phạm Trung Hiếu — Nhóm trưởng Nhóm 14*
