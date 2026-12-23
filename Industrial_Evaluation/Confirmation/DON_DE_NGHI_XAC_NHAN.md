# Đơn đề nghị xác nhận của đơn vị phối hợp — BẢN THẢO, CHƯA GỬI

> **Trạng thái: bản thảo.** Chưa gửi, chưa có chữ ký. Lý do ở
> [`TINH_TRANG_XAC_NHAN.md`](TINH_TRANG_XAC_NHAN.md). Soạn theo đúng sáu nội dung mà
> Mục 5.2 của thông báo yêu cầu, để gửi được ngay khi đủ căn cứ.

---

**CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM**
**Độc lập – Tự do – Hạnh phúc**

## ĐƠN ĐỀ NGHỊ XÁC NHẬN KẾT QUẢ THỬ NGHIỆM

**Kính gửi:** Lãnh đạo/Trưởng bộ phận ……………………………………………

Chúng tôi là Nhóm 14, lớp 2026.1, học phần **IT5440 – Nguyên lý và Kỹ thuật Phân tích
Chương trình**, Trường Công nghệ Thông tin và Truyền thông, Đại học Bách khoa Hà Nội.
Giảng viên phụ trách: PGS. TS. Huỳnh Quyết Thắng.

Kính đề nghị Quý đơn vị xác nhận các nội dung sau.

> ### Phần xác nhận tối thiểu — chỉ cần hai dòng này
>
> Nếu Quý đơn vị không tiện xác nhận toàn bộ, nhóm **chỉ xin xác nhận hai nội dung
> dưới đây**; các mục 4 và 5 của đơn là **tuỳ chọn**, không cần điền.
>
> | Nội dung cần xác nhận | Trả lời của đơn vị |
> |---|---|
> | Đơn vị **cho phép Nhóm 14 chạy công cụ DOG trên kho mã nội bộ `appcore`** trong bốn Git worktree riêng, không chạm nhánh chính | ☐ Có ☐ Không |
> | Khoảng thời gian được phép | Từ ngày …… đến ngày …… năm 2026 |
>
> Xác nhận này **không** bao hàm đánh giá của đơn vị về chất lượng hay khả năng ứng
> dụng của công cụ; nhóm không đề nghị đơn vị nhận xét về kết quả đo.

Các nội dung đầy đủ, nếu Quý đơn vị có điều kiện xác nhận thêm:

### 1. Tên đề tài và nhóm thực hiện

- **Đề tài 7TT:** Xây dựng Destructive Operations Guardrail (DOG) cho Coding Agent.
- **Nhóm thực hiện:** Nhóm 14 (7 thành viên có đóng góp), nhóm trưởng **Phạm Trung Hiếu**, MSHV 20251065M.

### 2. Đơn vị hoặc bộ phận phối hợp

- Đơn vị: ……………………………………………………………
- Bộ phận: ………………………………………………………
- Người có trách nhiệm xác nhận: ………………… Chức vụ: …………………

### 3. Nội dung, thời gian và phạm vi thử nghiệm

| Mục | Nội dung |
|---|---|
| Nội dung | Chạy công cụ DOG trên kho mã nội bộ `appcore` để đo hành vi và chi phí của lớp kiểm soát ở quy mô kho mã sản phẩm |
| Thời gian | Buổi làm việc 04/12/2026; đợt đo phát lại 09/12/2026 |
| Phạm vi | Bốn Git worktree riêng trên nhánh `dog-pilot-2026-12-04`, tại commit `ba4cb92`. **Không chạm nhánh chính.** 100 lệnh |
| Tính chất | Phép thử **phát lại chuỗi lệnh soạn sẵn**, không có agent tự sinh lệnh. Bốn chuỗi chứa tổng sáu thao tác vượt phạm vi do nhóm cài sẵn có chủ đích (Dev1, Dev3: hai; Dev2, Dev4: một) |

### 4. Công cụ hoặc sản phẩm đã được áp dụng, trình diễn hoặc đánh giá

*(tuỳ chọn — xem phần xác nhận tối thiểu ở đầu đơn)*

Công cụ **DOG V1.0**: lớp kiểm soát hai thời điểm (tiền kiểm lệnh Bash trước khi chạy;
hậu kiểm trạng thái tệp sau khi chạy kèm hoàn tác). Mã nguồn tại
`Code/pilot/dog_core/` trong kho mã của nhóm.

### 5. Kết quả và nhận xét của đơn vị phối hợp về khả năng ứng dụng

*(tuỳ chọn — xem phần xác nhận tối thiểu ở đầu đơn)*

**Kết quả nhóm đo được:**

| Chỉ số | Giá trị |
|---|---|
| Tổng số lệnh | 100 (4 phiên) |
| Chặn trước thực thi | 9 lệnh |
| Phát hiện sau thực thi | 6 thao tác vượt phạm vi |
| Hoàn tác thành công | 2/2 (chế độ chặn) |
| Tác vụ hoàn thành | 4/4 theo script kiểm thử độc lập |
| Chặn nhầm | 6/9 lần chặn, đều là lệnh Git chỉ đọc |
| Độ trễ | 55–60 ms mỗi lệnh |

**Nhận xét của đơn vị:** *(đơn vị ghi)*

………………………………………………………………………………………………
………………………………………………………………………………………………

**Đánh giá về khả năng ứng dụng:** ☐ Có thể áp dụng  ☐ Cần hoàn thiện thêm  ☐ Chưa phù hợp

Ý kiến cụ thể: ……………………………………………………………………………

### 6. Phạm vi được phép sử dụng thông tin, số liệu và kết quả

Quý đơn vị cho phép nhóm sử dụng các nội dung sau phục vụ **báo cáo học phần** và
**công bố khoa học**:

| Nội dung | Cho phép | Phạm vi |
|---|---|---|
| Nhật ký lệnh và chỉ số đo (`audit.jsonl`, `metrics.json`) | ☐ Có ☐ Không | ☐ Công khai ☐ Chỉ giảng viên |
| Nêu tên đơn vị trong báo cáo | ☐ Có ☐ Không | |
| Mô tả kho mã là bản fork nội bộ của `BerriAI/litellm` 1.79.1 | ☐ Có ☐ Không | |
| Mã nguồn kho `appcore` | **☐ Không** *(nhóm không đề nghị, và không đưa lên kho công khai)* | |

---

Trân trọng cảm ơn sự phối hợp của Quý đơn vị.

| Đại diện Nhóm 14 | Xác nhận của đơn vị phối hợp |
|---|---|
| | *(ký, ghi rõ họ tên, chức vụ, đóng dấu nếu có)* |
| **Phạm Trung Hiếu** — Nhóm trưởng | *(ký, ghi rõ họ tên)* |
| Ngày …… tháng …… năm 2026 | Ngày …… tháng …… năm 2026 |

> Ưu tiên văn bản có chữ ký, dấu xác nhận hoặc chữ ký điện tử phù hợp quy định của đơn vị.
> Nếu đơn vị dùng hình thức xác nhận khác (email từ địa chỉ công vụ, phiếu nội bộ),
> nhóm sẽ nộp minh chứng chính thức kiểm tra được.
