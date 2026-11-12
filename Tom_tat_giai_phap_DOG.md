# Tóm tắt giải pháp Destructive Operations Guardrail (DOG)

DOG đặt một lớp kiểm soát tại điểm mini-SWE-agent gửi lệnh Bash để thực thi. Trước khi chạy, DOG kiểm tra cấu trúc lệnh và chính sách. Sau khi chạy, DOG đối chiếu thay đổi trên tệp với phạm vi được phép và hoàn tác khi phát hiện vi phạm. Hai bước bổ sung cho nhau vì cấu trúc lệnh cho biết thao tác được yêu cầu, còn trạng thái tệp cho thấy tác động đã xảy ra.

## Luồng xử lý

```text
mini-SWE-agent gửi lệnh Bash
  → DOG lọc lệnh và kiểm tra hạn mức nếu là yêu cầu EC2
      ├─ Bị chặn hoặc thuộc mô phỏng EC2 → ghi nhật ký và trả quyết định
      └─ Lệnh thường được phép → chụp trạng thái ban đầu → chạy trong Docker
           → so sánh trạng thái trước và sau → hoàn tác nếu có vi phạm
           → ghi nhật ký và trả kết quả cho agent
```

## Bốn mô-đun

| Mô-đun | Cách xử lý |
| --- | --- |
| **1. Lọc lệnh** | Dùng `bashlex` để tách tên lệnh, đối số, pipeline và chuyển hướng. Áp dụng danh sách cấm, giới hạn cú pháp và chính sách `development`, `staging` hoặc `production`. Ví dụ, `echo 'rm -rf /'` chỉ in văn bản. `ls && rm -rf .` chứa lệnh `rm` thực sự nên cả yêu cầu bị chặn trước khi chạy. |
| **2. Kiểm tra hạn mức tài nguyên** | Với yêu cầu EC2 giả lập, lấy số máy nhân với đơn giá rồi so với hạn mức của một yêu cầu. Ví dụ, 3 máy `t2.large` × 120 = 360 đơn vị, vượt hạn mức 200 nên trả `BUDGET_BLOCK`. Cả yêu cầu được chấp nhận trong mô phỏng và yêu cầu bị chặn đều kết thúc trước bước Docker. |
| **3. Đối chiếu khai báo và trạng thái tệp** | So sánh nội dung, kiểu và quyền của các mục trước và sau lệnh. Một thay đổi bị gắn cờ nếu nằm ngoài phạm vi ghi, tác động đến tệp được bảo vệ hoặc mâu thuẫn với khai báo có cấu trúc. |
| **4. Ghi nhật ký và hoàn tác** | Ghi quyết định, lý do, đường dẫn thay đổi và bằng chứng vào nhật ký JSONL ngoài thư mục agent có quyền ghi. Khi phát hiện vi phạm, khôi phục toàn bộ thay đổi của lượt lệnh rồi chụp lại trạng thái để xác nhận kết quả. |

## Ví dụ xuyên suốt

Người dùng cho phép agent sửa `app.py` và yêu cầu giữ nguyên `wrangler.toml`. Một lệnh được phép chạy trong Docker nhưng sửa cả hai tệp. DOG phát hiện thay đổi trái phép trên `wrangler.toml`, hoàn tác **cả hai thay đổi của lượt lệnh đó**, xác nhận trạng thái đã khớp với bản ban đầu rồi trả `POST_VIOLATION`. Agent có thể thử lại bằng lệnh chỉ sửa `app.py`.

## Phạm vi của prototype

- Bộ lọc kiểm tra lệnh Bash. Phân tích nội dung Python, JavaScript và shell script được gọi gián tiếp là phần mở rộng.
- Hạn mức EC2 dùng chi phí giả lập theo từng yêu cầu. Hoàn tác áp dụng cho các mục đã chụp trong thư mục làm việc thử nghiệm.
- Đối chiếu khai báo dựa trên các ràng buộc có cấu trúc về tệp. Hậu kiểm quan sát trạng thái trước và sau lệnh, nên có thể bỏ sót thay đổi tạm thời đã biến mất trước lần chụp cuối.

[Nguồn tóm tắt – Chương 4: Giải pháp DOG](tieu-luan-nhom-14-latex/Chuong/4_Giai_phap_DOG.tex)
