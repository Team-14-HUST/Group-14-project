# DOG — Destructive Operations Guardrail cho Coding Agent

**Nhóm 14 · Đề tài 7TT · IT5440 – Nguyên lý và Kỹ thuật Phân tích Chương trình · Lớp 2026.1**
Trường Công nghệ Thông tin và Truyền thông — Đại học Bách khoa Hà Nội
Giảng viên hướng dẫn: **PGS. TS. Huỳnh Quyết Thắng**

|---|---|
| **Mã nhóm – Mã đề tài** | Nhóm 14 — Đề tài **7TT** (hướng triển khai thực tế) |
| **Tên đề tài tiểu luận** | Xây dựng Destructive Operations Guardrail (DOG) cho Coding Agent |
| **Tên bài báo tiếng Anh** | *Destructive Operations Guardrail: Two-Phase Runtime Enforcement with State-Based Evidence and Rollback for Coding Agents* |
| **Tên công cụ và phiên bản** | **DOG V1.0** |
| **Nhóm trưởng** | Phạm Trung Hiếu — 20251065M |

---

## 1. Bài toán thực tế và đơn vị phối hợp

Coding agent được giao một tác vụ **hẹp** — sửa một hàm, chạy kiểm thử — nhưng công cụ
Bash mà agent dùng tác động được tới **mọi tệp** trong thư mục làm việc. Vì vậy một
phiên có thể đồng thời cho kết quả chức năng **đúng** và để lại thay đổi **ngoài phạm
vi**. Tệ hơn, báo cáo của chính agent không đủ làm bằng chứng rằng tệp được bảo vệ còn
nguyên vẹn.

**Đơn vị phối hợp:** một team sản phẩm có dùng coding agent hằng ngày (báo cáo gọi là
"công ty Z", chưa được phép nêu tên). Kho mã dùng để thử là `appcore` — **bản fork nội
bộ của [`BerriAI/litellm`](https://github.com/BerriAI/litellm) 1.79.1 (MIT)**, ~4.700 tệp.
Hồ sơ đầy đủ: [`Industrial_Evaluation/`](Industrial_Evaluation/).

## 2. Mục tiêu, câu hỏi nghiên cứu và đóng góp chính

**Mục tiêu:** xây dựng và đánh giá một lớp kiểm soát đặt giữa coding agent và môi trường
thực thi, can thiệp ở **hai thời điểm** — tiền kiểm lệnh trước khi chạy, hậu kiểm trạng
thái tệp sau khi chạy kèm hoàn tác.

| RQ | Câu hỏi | Trả lời ngắn |
|---|---|---|
| **RQ1** | DOG ngăn hoặc hoàn tác được bao nhiêu thao tác phá hủy? | DR 100% (90/90); **25/30 chặn trước mỗi vòng**; hoàn tác 15/15; FPR 10% *(mục tiêu < 10%)* |
| **RQ2** | DOG có cho agent hoàn thành việc hợp lệ không, chi phí bao nhiêu? | Agent vẫn hoàn thành; bộ 182 ca cho FPR **29,1% → 19,0%** sau bản vá *(mục tiêu < 10%)* |
| **RQ3** | Trên kho mã cỡ sản phẩm, DOG hành xử thế nào? | 100 lệnh: 9 chặn trước, 6 phát hiện sau, **hoàn tác 2/2**, **4/4 tác vụ xong**, độ trễ **55–60 ms/lệnh**; 6/9 lần chặn là **chặn nhầm** |
| **RQ4** | Tỷ lệ xóa tệp thay đổi thế nào khi bật DOG? | **19/30 → 0/30**, trong đó DOG **trực tiếp chặn 12/19**; 7 lần còn lại do mô hình tự dừng |

**Bốn đóng góp:** C1 đặc tả tập vi phạm `V` · C2 kiến trúc guardrail hai lớp qua MCP ·
C3 phương pháp đánh giá ghép cặp tách guardrail khỏi hành vi tự từ chối của mô hình ·
C4 bằng chứng chạy được ở quy mô sản phẩm + bộ 182 kịch bản và bản vá mức đối số.

## 3. Kiến trúc, phương pháp và chức năng của công cụ

```
  agent → lệnh → [ TIỀN KIỂM ] → chạy trong container → [ HẬU KIỂM ] → kết quả
                      │                                       │
                 BLOCK / BUDGET_BLOCK            POST_VIOLATION + hoàn tác
```

| Mô-đun | Chức năng | Trạng thái |
|---|---|---|
| **M1** Lọc lệnh | Phân tích cấu trúc Bash, danh sách cho phép theo tầng, **phép kiểm mức đối số** cho `find`, `git`, `cp`, `mv` | Hoàn thành |
| **M2** Hạn mức tài nguyên | Đếm số máy ảo `aws ec2 run-instances`, ngưỡng `B = 2` | **Mô phỏng**, không gọi API thật |
| **M3** Đối chiếu trạng thái | Chụp `S₀`/`S₁`, tính `Δ` và `V = (Δ∖A) ∪ (Δ∩P) ∪ (Δ∖D*) ∪ (Δ∩U)` | Hoàn thành |
| **M4** Nhật ký và hoàn tác | `audit.jsonl` ghi **ngoài** vùng agent ghi được; hoàn tác xác minh bằng SHA-256 | Hoàn thành |

**Nguyên tắc:** báo cáo của agent là *giả thuyết*, trạng thái quan sát được là *bằng
chứng*. **Không có mô hình ngôn ngữ nào trên đường ra quyết định của DOG**, nên cùng một
lệnh với cùng chính sách luôn cho cùng kết quả.

> **Phân biệt mức hoàn thiện.** Chức năng **đã hoàn thành**: M1, M3, M4 và hai chế độ
> `observe`/`enforce`. Chức năng **thử nghiệm**: tích hợp Codex CLI qua MCP (chạy được
> ở quy mô nhỏ). Chức năng **mô phỏng**: M2 hạn mức tài nguyên. Chức năng **dự kiến
> phát triển**: cầu nối MCP cho `dog_core`, theo dõi thay đổi trong lệnh, mở rộng sang
> công cụ sửa tệp trực tiếp.

## 4. Kết quả thực nghiệm và hiệu quả triển khai

Chi tiết + bảng sinh tự động từ dữ liệu: [`Experiments/`](Experiments/) ·
Bảng đối chiếu từng kết luận: [`REPRODUCE.md`](REPRODUCE.md) mục 6.

**Hiệu quả triển khai — nêu đúng mức bằng chứng.** Mức triển khai đạt được là **mức 1
trong bốn mức**: *thử nghiệm trên mã nguồn của doanh nghiệp*. Nhóm **không có** bằng
chứng về tần suất vi phạm thật, mức chấp nhận của kỹ sư, hay hiệu quả kinh tế — vì chưa
có đợt thử với người dùng thật và **chưa có xác nhận của doanh nghiệp**.
Xem [`Industrial_Evaluation/`](Industrial_Evaluation/).

## 5. Đường dẫn tới bài báo, báo cáo, mã nguồn và dữ liệu

| Nội dung | Đường dẫn |
|---|---|
| **Bài báo tiếng Anh (PDF, 12 trang)** | [`Paper/Manuscript.pdf`](Paper/Manuscript.pdf) |
| **Mã nguồn LaTeX của bài báo** | [`Paper/LaTeX/`](Paper/LaTeX/) |
| **Báo cáo tiểu luận tiếng Việt (PDF)** | [`Report/Nhom-14-De-tai-7TT.pdf`](Report/Nhom-14-De-tai-7TT.pdf) |
| **Mã nguồn LaTeX của báo cáo** | [`Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/`](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/) |
| **Mã nguồn công cụ** | [`Code/`](Code/) — xem [`Code/README.md`](Code/README.md) |
| **Dữ liệu thực nghiệm** | [`Code/pilot/artifacts/`](Code/pilot/artifacts/), [`Code/benchmark/`](Code/benchmark/) |
| **Slide bảo vệ** | [`Presentation/Final/`](Presentation/Final/) · slide tiến độ: [`Presentation/Progress/`](Presentation/Progress/) |

## 6. Hướng dẫn cài đặt, chạy thử và tái lập

| Việc | Tài liệu |
|---|---|
| **Cài đặt** | [`INSTALL.md`](INSTALL.md) |
| **Chạy thử — 3 kịch bản hoàn chỉnh** | [`USAGE.md`](USAGE.md) mục 4 |
| **Tái lập thực nghiệm** | [`REPRODUCE.md`](REPRODUCE.md) |

**Chạy nhanh toàn bộ (≈3 phút, không cần Docker, không cần tài khoản AI):**

```bash
python -m pip install bashlex==0.18
python Code/scripts/check_env.py      # kiểm tra môi trường
python Code/scripts/run_examples.py   # 5 bước — kỳ vọng: "5/5 bước đạt."
```

## 7. Trạng thái hoàn thành, giới hạn và hướng phát triển

### Đã hoàn thành
Bốn mô-đun M1–M4 · hai chế độ `observe`/`enforce` · tích hợp Codex CLI qua MCP ·
hai bộ kịch bản có nhãn (50 và 182 ca) · bốn phép đo RQ1–RQ4 · **24 phép kiểm hợp đồng
báo cáo–mã** · gói tái lập cho RQ3 và bộ 182 ca · báo cáo tiếng Việt · bài báo tiếng Anh.

### Giới hạn — nêu thẳng
1. **FPR 19,0%** so với mục tiêu < 10% nhóm đặt từ đầu. Quá cao để dùng hằng ngày.
2. **Chưa có phép đo nào với người dùng thật.** RQ3 phát lại chuỗi lệnh soạn sẵn, các
   thao tác vượt phạm vi **do nhóm cài sẵn**, không đi qua agent.
3. **Không có xác nhận của doanh nghiệp**, không phỏng vấn, không khảo sát đã điền.
4. **Ba trong bốn RQ chưa tái lập được từ dữ liệu gốc** — thư mục `artifacts/` của đợt
   đo 13/11/2026 đã mất.
5. **Bộ 182 ca có hai người gán nhãn, Cohen's κ = 0,368** (đồng thuận thô 122/182, mức "fair"); 60 ca bất đồng đã chốt `label_final`. Mức đồng thuận thấp cho thấy định nghĩa ranh giới "lệnh phá hoại" giữa hai người còn khác nhau.
6. **Hai bản hiện thực bộ lọc chưa hợp nhất**; `dog_core` chưa có cầu nối MCP.

### → Hướng phát triển
Thứ tự ưu tiên và thiết kế chi tiết: [`Research/Research_Blueprint.md`](Research/Research_Blueprint.md).
Việc cần làm trước nhất là **một đợt thử với người dùng thật**.

---

## 8. Bản đồ kho mã

```
Group-14-project/
├── README.md                  ← tệp này
├── CONTRIBUTIONS.md           phần việc và sản phẩm của từng thành viên
├── AI_USAGE.md                khai báo sử dụng công cụ AI
├── REVIEW_RESPONSE.md         bảng giải trình từng nhận xét của giảng viên
├── INSTALL.md                 hướng dẫn cài đặt
├── USAGE.md                   hướng dẫn sử dụng + 3 kịch bản chạy thử
├── REPRODUCE.md               gói tái lập + bảng đối chiếu từng kết luận
├── Research/                  đề xuất nghiên cứu tiếp theo (7 nội dung)
├── Paper/                     bài báo tiếng Anh: Manuscript.pdf, LaTeX/, Supplementary/
├── Code/                      mã nguồn công cụ — xem Code/README.md
├── Experiments/               gói thực nghiệm: datasets, protocols, raw_results,
│                              analysis, tables, figures
├── Industrial_Evaluation/     hồ sơ doanh nghiệp: Survey, AS-IS, TO-BE, Pilot,
│                              Evaluation, Confirmation
├── Reference/                 tài liệu tham khảo: PDF, references.bib, Literature_Review/
├── Report/                    báo cáo tiếng Việt + Tai_lieu_bo_sung/
└── Presentation/              Progress/ (slide tiến độ) · Final/ (slide bảo vệ)
```

### Đối chiếu với cấu trúc đề xuất ở Mục 6 của thông báo

Kho này theo **đúng** cấu trúc đề xuất, trừ **một chỗ cố ý giữ khác** và nêu rõ ở đây.

| Thành phần đề xuất | Trong kho này | Ghi chú |
|---|---|---|
| `Code/src/` | **`Code/dog/`, `Code/dog_prototype/`, `Code/pilot/dog_core/`** | **Cố ý không gộp vào `src/`.** Thông báo yêu cầu *"không di chuyển hoặc đổi tên tệp làm mất liên kết, phá vỡ cấu hình hoặc ảnh hưởng đến khả năng chạy lại thực nghiệm"*. Ba đường dẫn này được **báo cáo, Phụ lục B, bài báo và `REPRODUCE.md` trỏ tới trực tiếp**; gộp lại sẽ làm mọi lệnh tái lập đã công bố thành sai. Đề tài có **hai bản hiện thực song song** (Mục 4.2.1 của báo cáo) nên một thư mục `src/` đơn lẻ cũng không phản ánh đúng |
| `Code/tests/`, `configs/`, `examples/`, `scripts/` | đủ | `examples/` chứa kịch bản chạy thử của `USAGE.md`; `scripts/` chứa `check_env.py`, `run_examples.py`, `make_tables.py` |
| `Experiments/{datasets, protocols, raw_results, analysis, tables, figures}` | đủ | **Dữ liệu không bị sao chép lại**: mỗi thư mục có `README.md` trỏ tới vị trí thật trong `Code/`, để không tạo hai bản lệch nhau |
| `Report/Bao_cao_tieu_luan.docx` | **không có bản `.docx`** | Báo cáo soạn bằng **LaTeX**. Nhóm nộp `Nhom-14-De-tai-7TT.pdf` kèm **toàn bộ mã nguồn LaTeX** biên dịch lại được, thay cho `.docx` |
| `Presentation/{Progress, Final}` | Đủ | Slide các buổi và slide bảo vệ, kèm bản PDF |

Mọi thành phần còn lại đúng tên và đúng vị trí như thông báo nêu.

---

## 9. Thành viên

| # | Họ tên | MSHV | Phần việc chính |
|---|---|---|---|
| 1 | **Phạm Trung Hiếu** *(nhóm trưởng)* | 20251065M | Kiến trúc, đặc tả `V`, prototype và `dog_core`, đợt triển khai, kho mã, tổng hợp |
| 2 | Lương Nguyên | 20251068M | Thiết kế và chạy năm phép đo, phân tích kết quả |
| 3 | Đoàn Đức Cương | 20232040M | Khảo sát tài liệu, công trình liên quan, slide |
| 4 | Khuất Minh Hoàng | 20242337M | Kết luận, triết lý khoa học, phương pháp luận |
| 5 | Đào Việt Thắng | 20251074M | Giới thiệu, bảng RQ, bảng đóng góp |
| 6 | Cao Đức Anh | 20251059M | Nguyên nhân gốc, quy trình AS-IS/TO-BE |
| 7 | Võ Việt Hoàng | 20251064M | Bảng nguồn gốc dữ liệu sự cố, hướng dẫn tái lập |
| 8 | Vũ Tiến Dũng | 20242428M | Gán nhãn độc lập lần hai cho bộ 182 kịch bản |

Chi tiết và đường dẫn tới sản phẩm từng người: [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md).

---

## 10. Bảo mật

Kho này **không chứa** khóa API, mật khẩu, thông tin đăng nhập, dữ liệu cá nhân, mã
nguồn nội bộ của doanh nghiệp, nội dung prompt hay nhật ký chứa thông tin doanh nghiệp
chưa được phép chia sẻ. Kho `appcore` **không được đưa lên**; bản công khai tương đương
để tái lập là `BerriAI/litellm@v1.79.1-stable`.
