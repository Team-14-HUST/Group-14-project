# Industrial_Evaluation — Hồ sơ triển khai tại doanh nghiệp

Nhóm 14 · Đề tài 7TT · IT5440 · Cập nhật 19/12/2026

Thư mục này tập hợp hồ sơ khảo sát và triển khai theo Mục 5.1 của thông báo học phần.

---

## ⚠ Đọc trước: phạm vi của bằng chứng trong thư mục này

Theo nhận xét lần 2 của giảng viên, nhóm nêu rõ ngay từ đầu để không ai đọc sai:

> **Đợt đo đã thực hiện là một phép thử kỹ thuật, không phải một đợt thử nghiệm với
> người dùng hay với agent.** `run_pilot.py` **phát lại** bốn chuỗi lệnh do nhóm soạn
> sẵn trên một bản fork nội bộ của LiteLLM 1.79.1, mỗi chuỗi chứa **hai thao tác vượt
> phạm vi do nhóm cài sẵn có chủ đích**. Phép thử **không** đi qua Codex hay bất kỳ mô
> hình nào, và **không** đo tần suất vi phạm của người dùng hay của agent.

| Nhóm đã có bằng chứng về | Nhóm **chưa** có bằng chứng về |
|---|---|
| DOG chạy được trên kho mã cỡ sản phẩm (~4.700 tệp) | Tần suất vi phạm trong công việc thật |
| Độ trễ 55–60 ms mỗi lệnh ở quy mô đó | Mức chấp nhận chủ quan của kỹ sư |
| Hoàn tác thành công 2/2 lần theo mã băm | Hiệu quả kinh tế của việc áp dụng |
| 4/4 tác vụ vẫn hoàn thành theo kiểm thử độc lập | Hành vi của agent thật trên kho mã này |
| Chi phí: 6/9 lần chặn là chặn nhầm | Nhận xét, phản hồi của người dùng tại đơn vị |

---

## 1. Mức độ triển khai

Thông báo phân biệt bốn mức. Nhóm xác định đúng mức của mình:

| Mức triển khai | Trạng thái | Căn cứ |
|---|---|---|
| **1. Thử nghiệm trên dữ liệu hoặc mã nguồn của doanh nghiệp** | ✅ **ĐÃ ĐẠT** | DOG chạy thật trên kho `appcore` tại `ba4cb92` trong Git worktree riêng cho từng phiên; 100 lệnh thực thi thật, có nhật ký và mã băm trạng thái |
| 2. Thực nghiệm có kịch bản trong môi trường doanh nghiệp | ⚠️ **ĐẠT MỘT PHẦN** | Có kịch bản và chạy trong môi trường của team, nhưng là **phát lại** chuỗi lệnh soạn sẵn, không phải một buổi thực nghiệm có người thao tác |
| 3. Thử nghiệm có sự tham gia của người sử dụng thực tế | ❌ **CHƯA ĐẠT** | Không có kỹ sư nào thao tác trong lúc DOG chạy; phiếu khảo sát chưa ai điền |
| 4. Triển khai tích hợp vào quy trình đang vận hành | ❌ **CHƯA ĐẠT** | DOG chưa nằm trong quy trình làm việc hằng ngày của team nào |

**Hệ quả nhóm tự áp dụng:** mọi kết luận về hiệu quả ứng dụng trong báo cáo được giới
hạn đúng ở **mức 1**. Báo cáo không phát biểu điều gì vượt mức bằng chứng này.

---

## 2. Thông tin về đơn vị phối hợp

| Mục | Nội dung |
|---|---|
| Tên đơn vị | **Chưa được phép công bố.** Báo cáo gọi là "công ty Z" |
| Bộ phận phối hợp | Một team sản phẩm có sử dụng coding agent trong công việc hằng ngày |
| Người liên hệ | Thông qua nhóm trưởng Phạm Trung Hiếu |
| Kho mã dùng để thử | `appcore` — **bản fork nội bộ của [`BerriAI/litellm`](https://github.com/BerriAI/litellm) phiên bản 1.79.1, giấy phép MIT**, đã đổi tên gói. Commit `ba4cb92` không có trên kho công khai |
| Phạm vi được phép công bố | Nhật ký lệnh và chỉ số đo đã được phép công bố. **Mã nguồn kho `appcore` không được đưa lên kho công khai** |
| Đường tái lập cho người chấm | Cùng bộ kịch bản chạy được trên tag công khai `v1.79.1-stable`, sai khác chỉ ở tên gói |

> Việc khai báo `appcore` là fork của LiteLLM là **tiếp thu trực tiếp nhận xét lần 2**
> của giảng viên. Lý do cũ "không công bố vì là mã nguồn doanh nghiệp" đã được bỏ.

---

## 3. Bản đồ thư mục

| Thư mục | Nội dung | Trạng thái |
|---|---|---|
| [`Survey/`](Survey/) | Phiếu khảo sát, bộ câu hỏi phỏng vấn, tình trạng thu thập | ⚠️ Công cụ đã soạn, **chưa thu được dữ liệu** |
| [`AS-IS/`](AS-IS/) | Quy trình đang áp dụng và các hạn chế cần giải quyết | ✅ Có |
| [`TO-BE/`](TO-BE/) | Quy trình đề xuất sau khi ứng dụng DOG, phân vai, điều kiện chuyển bước | ✅ Có |
| [`Pilot/`](Pilot/) | Kịch bản, nhật ký, kết quả đợt đo đã thực hiện; thiết kế đợt pilot thật còn thiếu | ✅ Có (phạm vi ở mục ⚠ trên) |
| [`Evaluation/`](Evaluation/) | Phương pháp đo hiệu quả, chi phí, hạn chế và khả năng áp dụng | ✅ Có |
| [`Confirmation/`](Confirmation/) | Xác nhận của doanh nghiệp | ❌ **Chưa có.** Xem [`TINH_TRANG_XAC_NHAN.md`](Confirmation/TINH_TRANG_XAC_NHAN.md) |

---

## 4. Đối chiếu với từng gạch đầu dòng của Mục 5.1 thông báo

| Yêu cầu | Trạng thái | Nơi xem |
|---|---|---|
| Thông tin về doanh nghiệp hoặc bộ phận phối hợp, trong phạm vi được phép công bố | ✅ | Mục 2 ở trên |
| Phiếu khảo sát, biên bản phỏng vấn hoặc tài liệu ghi nhận hiện trạng | ❌ **Chưa có** | [`Survey/TINH_TRANG_THU_THAP.md`](Survey/TINH_TRANG_THU_THAP.md) |
| Sơ đồ và mô tả quy trình AS-IS, TO-BE | ✅ | [`AS-IS/`](AS-IS/), [`TO-BE/`](TO-BE/) |
| Bài toán thực tế được lựa chọn để thử nghiệm | ✅ | [`Pilot/BON_TAC_VU.md`](Pilot/BON_TAC_VU.md) |
| Thời gian, môi trường, quy mô dữ liệu và đối tượng tham gia | ✅ | [`Pilot/README.md`](Pilot/README.md) mục 2 |
| Kịch bản triển khai, kết quả thử nghiệm, nhật ký hoặc minh chứng | ✅ | [`Pilot/`](Pilot/); nhật ký gốc ở [`../Code/pilot/artifacts/`](../Code/pilot/artifacts/) |
| Phương pháp đo lường hiệu quả, chi phí, hạn chế và khả năng áp dụng | ✅ | [`Evaluation/`](Evaluation/) |
| Nhận xét, phản hồi hoặc đánh giá của cán bộ, kỹ sư, người sử dụng | ❌ **Chưa có** | [`Confirmation/TINH_TRANG_XAC_NHAN.md`](Confirmation/TINH_TRANG_XAC_NHAN.md) |

**6/8 mục đã có.** Hai mục còn thiếu đều cần người của đơn vị phối hợp tham gia; nhóm
không tự tạo ra được và **không thay thế bằng số liệu khác**.
