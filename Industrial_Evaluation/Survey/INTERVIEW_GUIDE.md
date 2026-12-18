# Bộ câu hỏi phỏng vấn bán cấu trúc — hiện trạng dùng coding agent

Nhóm 14 · Đề tài 7TT · IT5440 · **CHƯA THỰC HIỆN BUỔI NÀO**

Mục tiêu: thay khoảng trống hiện trạng nêu ở Mục 3.1 của báo cáo bằng dữ liệu thu được
từ người thật. Đối tượng: **4–6 thành viên** của team sản phẩm. Thời lượng: 30–40 phút.

## Quy tắc đạo đức và ẩn danh

- Xin phép ghi âm; nếu không được phép thì ghi chép tay.
- Biên bản **ẩn danh**: không ghi tên người, tên dự án, tên khách hàng.
- Người được phỏng vấn có quyền dừng hoặc rút lại bất kỳ câu trả lời nào.
- Không hỏi về nội dung mã nguồn thuộc phạm vi bảo mật.

## A. Bối cảnh sử dụng (5 phút)

1. Anh/chị dùng coding agent nào, trong bao lâu rồi?
2. Một ngày làm việc điển hình, agent chạy khoảng bao nhiêu lệnh shell?
3. Agent chạy ở đâu — máy cá nhân, container, hay môi trường chung?
4. Có ràng buộc nào về việc agent được sửa tệp nào không? Ràng buộc đó được đặt ra thế nào?

## B. Sự cố đã gặp trong 3–6 tháng gần đây (15 phút)

5. Anh/chị có nhớ lần nào agent **thay đổi thứ không nằm trong việc được giao** không?
   Kể lại cụ thể.
   - Phát hiện ra lúc nào — ngay, cuối phiên, sau khi commit, hay sau khi merge?
   - Phát hiện bằng cách nào?
   - Khôi phục thế nào? Mất bao lâu?
6. Có lần nào agent **báo đã làm xong một việc mà thực tế chưa làm** không?
7. Có lần nào mất dữ liệu, hỏng cấu hình, hay hỏng môi trường vì một lệnh của agent không?
8. Có lần nào agent cấp phát tài nguyên đám mây vượt mức cần thiết không?
9. Trong các lần trên, lần nào nghiêm trọng nhất? Vì sao?

## C. Cách đang xử lý (10 phút)

10. Hiện anh/chị kiểm tra việc agent làm bằng cách nào? Có đọc hết `git diff` không?
11. Có bao giờ bỏ qua bước kiểm tra vì diff quá dài hoặc vì đang gấp không?
12. Nhóm có quy định hay công cụ nào ràng buộc agent không?
13. Điều gì khiến anh/chị **tin** hoặc **không tin** vào báo cáo của agent?

## D. Phản ứng với guardrail (10 phút)

14. Nếu có một lớp kiểm soát chặn lệnh nguy hiểm **trước khi chạy**, anh/chị kỳ vọng gì?
15. Nếu lớp đó thỉnh thoảng chặn nhầm một lệnh hợp lệ, **bao nhiêu lần một ngày** là
    mức anh/chị còn chấp nhận được?
16. Khi bị chặn, anh/chị muốn làm gì tiếp — xin duyệt, tự đổi cách làm, hay tắt luôn công cụ?
17. Nếu công cụ tự hoàn tác thay đổi ngoài phạm vi, anh/chị thấy yên tâm hay lo nó xoá nhầm?

## E. Kết (2 phút)

18. Có điều gì về chủ đề này mà tôi chưa hỏi nhưng anh/chị thấy quan trọng không?

---

## Cách xử lý dữ liệu sau phỏng vấn

1. Gỡ băng, ẩn danh hoá.
2. **Hai người mã hóa độc lập** gán nhãn loại sự cố theo khung phân loại 33 loại của
   Al Hasan & Biswas (`Reference/01_alhasan2026_*.pdf`).
3. Tính **Cohen's κ** giữa hai người; nếu κ < 0,6 thì thống nhất lại khung mã hoá rồi làm lại.
4. Lập bảng tần suất theo loại sự cố → **thay** cho khoảng trống ở Mục 3.1.
5. Lưu biên bản ẩn danh vào `Industrial_Evaluation/Survey/bien_ban/`.
