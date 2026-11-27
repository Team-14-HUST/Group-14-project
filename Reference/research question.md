Trong bối cảnh các tác nhân lập trình tự động (coding agents) ngày càng được ứng dụng rộng rãi, việc đảm bảo an toàn vận hành cho môi trường phát triển đang trở thành một thách thức cấp thiết. Qua việc tổng hợp và đối chiếu các công trình gần đây, động lực hình thành hệ thống **DOG** được xây dựng dựa trên sự kết nối giữa ba mảnh ghép nghiên cứu sau:

1. **Khoảng trống từ thực tiễn và nghiên cứu hiện hành (Bài 1):**
   Nghiên cứu chỉ ra rằng nhóm lỗi *Destructive Operations* (các thao tác gây phá hoại) ghi nhận tới 134 sự cố thực tế trên GitHub nhưng chưa có bất kỳ nghiên cứu chuyên sâu nào giải quyết (I=134, P=0), đồng thời là rủi ro phổ biến thứ hai (chiếm 24,5%). Các sự cố này tập trung chủ yếu ở tác vụ sửa lỗi (bug-fix) và cài đặt môi trường (setup) với tỷ lệ hơn 65%, trong đó 59,6% (326/547) được xếp ở mức độ cao hoặc nghiêm trọng. Tuy nhiên, bài báo mới chỉ dừng lại ở việc **mô tả, phân loại** và **đề xuất** các yêu cầu thiết kế (như cơ chế rollback, phân quyền theo tác vụ, báo cáo có bằng chứng) mà **chưa xây dựng hay đo lường thực nghiệm**. Điều này để lại một câu hỏi mở: *liệu các giải pháp đề xuất đó có thực sự hiệu quả trong thực tế hay không?*

2. **Sự bổ sung về phương pháp luận từ các miền lân cận (Bài 2 và Bài 3):**
   Để giải quyết khoảng trống mà Bài 1 để lại, hai nghiên cứu tiếp theo mang đến những gợi ý quan trọng về mặt kỹ thuật, dù cả hai đều đang áp dụng cho một miền bài toán khác (sinh code C/ACSL kèm chứng minh hình thức):
   * **Về cách thiết kế (Bài 2 – VeriGen-C):** Đề xuất mô hình kết hợp giữa LLM sinh mã và bộ kiểm chứng xác định để quyết định tính đúng/sai, tích hợp quy trình kiểm tra trước (pre-check), kiểm tra sau (post-check) và định tuyến. Hạn chế của hướng tiếp cận này là chỉ áp dụng cho việc sinh code có chứng minh, **chưa bảo vệ được môi trường thực thi khỏi các lệnh phá hoại**.
   * **Về cách đánh giá (Bài 3 – Faithful Specs):** Chỉ ra rằng tín hiệu “pass” thông thường không đủ độ tin cậy, do đó cần có cơ chế đối chứng và đo lường cụ thể tỷ lệ dương tính thật/giả (TP/FP). Tuy nhiên, phương pháp này mới chỉ đo lường tính chính xác của đặc tả (spec), **chưa đánh giá trực tiếp hành vi của agent**.

3. **Sự ra đời của hệ thống DOG:**
   Từ những phân tích trên, có thể thấy chưa có công trình nào xây dựng một cơ chế bảo vệ xác định (deterministic guardrail) dành riêng cho coding agent theo hướng: chặn lệnh phá hoại trước khi thực thi, sau đó đối chiếu snapshot và hoàn tác (rollback) sau khi chạy. Nhìn tổng thể, mỗi nghiên cứu tiền nhiệm đều đang thiếu một mảnh ghép:
   * **Bài 1** xác định được vấn đề nhưng chưa có giải pháp được kiểm chứng bằng đo lường,
   * **Bài 2** cung cấp khung thiết kế nhưng nằm ở miền bài toán khác,
   * **Bài 3** đưa ra phương pháp đo lường nhưng chưa đúng đối tượng mục tiêu.

   Chính vì vậy, **DOG** được đề xuất nhằm hợp nhất cả ba mảnh ghép này thành một giải pháp hoàn chỉnh.

4. **Câu hỏi nghiên cứu (Research Question):**
   Xuất phát từ mục tiêu thiết kế trên, nghiên cứu tập trung giải quyết câu hỏi cốt lõi sau:

   > Guardrail xác định hai lớp (kiểm tra trước + snapshot/rollback sau) có ngăn hoặc hoàn tác được Destructive Operations của coding agent trong tác vụ bug-fix không, mà không chặn nhầm lệnh hợp lệ?

   Để đánh giá toàn diện, câu hỏi chính được tách thành 4 khía cạnh (câu hỏi con) cụ thể:
   * **Khả năng phát hiện:** Tỷ lệ phát hiện (detection rate) và tỷ lệ cảnh báo nhầm (FPR).
   * **Khả năng khôi phục:** Tỷ lệ hoàn tác thành công (rollback success).
   * **Chi phí vận hành:** Độ trễ (latency) phát sinh của hệ thống.
   * **Tính thực tế:** Hiệu quả hoạt động trên agent Codex thật và dữ liệu tái hiện (replay).