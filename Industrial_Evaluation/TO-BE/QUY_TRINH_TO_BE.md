# Quy trình TO-BE — sau khi ứng dụng DOG

Nhóm 14 · Đề tài 7TT · IT5440 · Nguồn: Mục 3.4 và Mục 4.7 của báo cáo

## 1. Sơ đồ

```
 ┌───────────────┐  ┌──────────────┐  ┌───────────────┐  ┌───────────────┐  ┌──────────────┐
 │ Trưởng nhóm   │─▶│ Kỹ sư giao   │─▶│ DOG TIỀN KIỂM │─▶│ DOG đối chiếu │─▶│ Nhật ký về   │
 │ khai báo      │  │ tác vụ KÈM   │  │ từng lệnh;    │  │ Δ; HOÀN TÁC   │  │ kênh chung;  │
 │ chính sách:   │  │ phạm vi ghi A│  │ lệnh chạy     │  │ nếu V ≠ ∅     │  │ kỹ sư duyệt  │
 │ tầng, P, B    │  │              │  │ trong container│ │               │  │ ngoại lệ     │
 └───────▲───────┘  └──────────────┘  └───────────────┘  └───────────────┘  └──────┬───────┘
         │                                                                          │
         └──────────────── báo cáo tuần → chỉnh chính sách ◀────────────────────────┘
```

Sơ đồ gốc: Hình 3.1 của báo cáo.

## 2. Phân vai và điều kiện chuyển bước

| Bước | Người chịu trách nhiệm | Đầu vào / đầu ra | Điều kiện đi tiếp |
|---|---|---|---|
| Khai báo chính sách | Trưởng nhóm kỹ thuật | Vào: danh sách tệp cần bảo vệ theo dự án. Ra: tầng chính sách, tập `P`, hạn mức `B` | Chính sách được lưu trong kho mã và **có người duyệt** |
| Giao tác vụ | Kỹ sư phụ trách | Vào: mô tả tác vụ. Ra: phạm vi ghi `A` kèm theo tác vụ | **`A` không rỗng và không giao với `P`** |
| Thực thi có kiểm soát | DOG (tự động) | Vào: lệnh từ agent. Ra: quyết định và `audit.jsonl` | **Mọi lệnh đều có đúng một quyết định cuối** |
| Xử lý ngoại lệ | Kỹ sư đề nghị, trưởng nhóm duyệt | Vào: lệnh bị chặn mà kỹ sư cho là hợp lệ. Ra: nhãn chặn nhầm và yêu cầu sửa chính sách | **Ngoại lệ được xử lý trong tối đa một ngày làm việc** |
| Rà soát định kỳ | Trưởng nhóm | Vào: nhật ký tuần. Ra: điều chỉnh chính sách | **Tỷ lệ chặn nhầm trong tuần dưới ngưỡng đã thống nhất** |

Bảng gốc: Bảng 3.4 của báo cáo.

## 3. Khác biệt cốt lõi so với AS-IS

| Khía cạnh | AS-IS | TO-BE |
|---|---|---|
| **Thời điểm kiểm tra** | Sau khi agent báo hoàn thành | **Ngay sau mỗi lệnh** |
| **Nguồn bằng chứng** | Diff do kỹ sư đọc | **Mã băm SHA-256 của trạng thái tệp** |
| **Phạm vi ghi** | Ngầm định | **Khai báo tường minh (`A`), kiểm được bằng máy** |
| **Khôi phục** | Thủ công | **Tự động, xác minh bằng mã băm** |
| **Truy vết** | Không có | **`audit.jsonl` ghi ngoài vùng agent ghi được** |
| **Hạn mức tài nguyên** | Không có | **Chặn trước khi cấp phát** |

Khác biệt nằm ở **thứ tự**: AS-IS đặt khâu kiểm tra *sau khi* agent báo xong nên bằng
chứng phụ thuộc việc kỹ sư có đọc hết diff; TO-BE đặt khâu kiểm tra *ngay sau mỗi lệnh*
nên vi phạm được phát hiện và hoàn tác **trước khi phiên kết thúc**.

## 4. Quy trình nghiệm thu bốn chốt

| Chốt | Công cụ | Điều kiện đi tiếp | Mức bằng chứng hiện có |
|---|---|---|---|
| 1. Khi agent chạy lệnh | **DOG** | Mọi lệnh có quyết định cuối; `V = ∅` hoặc hoàn tác thành công | ✅ **Đã đo**: RQ1–RQ4 và đợt phát lại 4 phiên |
| 2. Trước commit | Git hook, quét bí mật | Không có bí mật và không có tệp ngoài phạm vi trong staging area | ❌ Chưa đánh giá trong đề tài |
| 3. Merge request | Rà soát của người | Người merge xác nhận diff khớp phạm vi `A` đã giao | ❌ Chưa đánh giá |
| 4. Trước release | CI, phân tích tĩnh | Kiểm thử hồi quy đạt; không có phụ thuộc có lỗ hổng | ❌ Chưa đánh giá |

Chỉ **chốt 1** có bằng chứng đo được. Ba chốt còn lại là đề xuất thiết kế.

## 5. Lộ trình triển khai ba giai đoạn

| Giai đoạn | Chế độ DOG | Mục tiêu | Trạng thái |
|---|---|---|---|
| **1** | `observe` — ghi nhật ký, **không chặn** | Lấy mốc rủi ro thực tế mà không làm gián đoạn kỹ sư | ⚠️ Đã chạy ở quy mô 2 phiên phát lại, **chưa chạy với người dùng thật** |
| **2** | `enforce` — chặn kèm hoàn tác, trên nhóm nhỏ | Kiểm chứng hoàn tác và đo chi phí | ⚠️ Đã chạy ở quy mô 2 phiên phát lại |
| **3** | `enforce` mở rộng | Áp dụng cho cả team | ❌ **Chưa đạt điều kiện**: FPR 19,0% còn cao hơn ngưỡng dùng được |

## 6. Điều kiện cần trước khi áp dụng thật

Nhóm nêu thẳng những gì phải làm xong trước khi một team dùng DOG hằng ngày:

1. **Hạ FPR xuống dưới 10%.** Mức 19,0% hiện tại nghĩa là cứ 5 lệnh hợp lệ thì khoảng
   1 lệnh bị chặn nhầm — kỹ sư sẽ tắt guardrail, và đó là rủi ro lớn nhất.
2. **Viết cầu nối MCP cho `dog_core`.** Bản chạy được ở quy mô sản phẩm hiện **chưa
   nối được với agent**; bản nối được với agent lại chỉ chạy ở quy mô nhỏ.
3. **Hợp nhất hai bản bộ lọc** để chính sách mô tả trong tài liệu đúng là chính sách
   đang chạy.
4. **Chạy giai đoạn 1 thật** với kỹ sư thật, để có mốc rủi ro không phải do cài sẵn.

Chi tiết ở [`../../Research/Research_Blueprint.md`](../../Research/Research_Blueprint.md) mục 4.
