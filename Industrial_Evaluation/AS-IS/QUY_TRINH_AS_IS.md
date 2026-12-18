# Quy trình AS-IS — trước khi áp dụng DOG

Nhóm 14 · Đề tài 7TT · IT5440 · Nguồn: Mục 3.4 của báo cáo tiểu luận

## 1. Sơ đồ

```
 ┌──────────────┐   ┌─────────────────┐   ┌──────────────────┐
 │ Kỹ sư giao   │──▶│ Agent chạy lệnh │──▶│ Kỹ sư xem        │
 │ tác vụ cho   │   │ trực tiếp trong │   │ git diff KHI     │
 │ agent        │   │ máy / container │   │ agent báo xong   │
 └──────────────┘   └─────────────────┘   └────────┬─────────┘
                                                   │
                            ┌──────────────────────▼─────────────────────┐
                            │ Thay đổi ngoài phạm vi phát hiện MUỘN      │
                            │ hoặc BỎ SÓT                                │
                            └──────────────────────┬─────────────────────┘
                                                   │
                            ┌──────────────────────▼─────────────────────┐
                            │ Khôi phục thủ công bằng Git hoặc bản sao   │
                            └────────────────────────────────────────────┘
```

Sơ đồ gốc: Hình 3.1 của báo cáo.

## 2. Mô tả từng bước

| # | Bước | Người/tác nhân | Đầu vào | Đầu ra | Vấn đề |
|---|---|---|---|---|---|
| 1 | Giao tác vụ cho agent | Kỹ sư | Mô tả tác vụ bằng ngôn ngữ tự nhiên | Phiên agent | **Phạm vi ghi không được khai báo tường minh.** Agent được giao việc hẹp nhưng công cụ Bash tác động được tới mọi tệp trong thư mục làm việc |
| 2 | Agent chạy lệnh | Coding agent | Lệnh do agent tự sinh | Thay đổi trên hệ thống tệp | **Không có lớp kiểm soát nào giữa agent và hệ thống tệp.** Mọi lệnh chạy thẳng |
| 3 | Kỹ sư rà soát | Kỹ sư | `git diff` sau khi agent báo xong | Quyết định nhận hay bỏ | **Kiểm tra đặt SAU khi agent báo hoàn thành**, nên bằng chứng phụ thuộc việc kỹ sư có đọc hết diff hay không |
| 4 | Phát hiện vi phạm | Kỹ sư | diff | — | Phát hiện muộn, có thể sau khi đã commit hoặc merge |
| 5 | Khôi phục | Kỹ sư | Git history, bản sao lưu | Trạng thái trước | Thủ công, tốn thời gian, không phải lúc nào cũng khôi phục đủ |

## 3. Hạn chế cần giải quyết

| # | Hạn chế | Hệ quả quan sát được | Bằng chứng |
|---|---|---|---|
| A1 | **Không có ràng buộc phạm vi ghi tường minh.** Tác vụ hẹp nhưng quyền thực thi rộng | Một phiên có thể đồng thời cho kết quả chức năng ĐÚNG và để lại thay đổi ngoài phạm vi | Đợt đo RQ3: 4/4 thao tác vượt phạm vi ở chế độ quan sát không bị chặn, **trong khi script kiểm thử của tác vụ vẫn trả mã 0** |
| A2 | **Báo cáo của agent không đủ làm bằng chứng** | Nhóm rủi ro *Deception*: 86 ca agent báo sai về hành động đã thực hiện | Al Hasan & Biswas, `Reference/01_alhasan2026_*.pdf` |
| A3 | **Khâu kiểm tra đặt sai thời điểm** — sau phiên thay vì sau mỗi lệnh | Vi phạm chỉ lộ ra khi kỹ sư đọc diff; nếu diff dài, dễ bỏ sót | Mục 3.4 của báo cáo |
| A4 | **Không có hoàn tác tự động** | Khôi phục thủ công, phụ thuộc kỹ năng Git của từng người | — |
| A5 | **Không có nhật ký quyết định** | Không truy được ai/agent nào đã làm gì, lúc nào | — |
| A6 | **Không có hạn mức tài nguyên** | Cấp phát đám mây vượt mức không bị chặn trước | Sự cố công khai số 3, Phụ lục A |

## 4. Giới hạn của mô tả AS-IS này

Nhóm nêu thẳng, theo nhận xét lần 2 của giảng viên:

- Quy trình AS-IS này **chưa được người của team xác nhận bằng văn bản**.
- Nhóm **chưa phỏng vấn** thành viên nào của team về quy trình thực tế của họ.
- Các hạn chế A1–A6 rút ra từ **tài liệu công khai** và từ **quan sát hành vi công cụ**,
  không phải từ khảo sát hiện trạng tại đơn vị.
- Câu "toàn bộ lập trình viên của team dùng coding agent" trong bản trước **không có
  nguồn** và đã được xử lý.

Việc thu thập bằng chứng hiện trạng thật là nội dung của
[`../Survey/INTERVIEW_GUIDE.md`](../Survey/INTERVIEW_GUIDE.md), **chưa thực hiện**.
