# Thông báo hoàn thành — Nhóm 14, Đề tài 7TT

> **Kho mã này đang công khai** (`https://api.github.com/repos/Team-14-HUST/Group-14-project`
> trả về 200 khi không đăng nhập), nên email và số điện thoại đã được gỡ khỏi tệp này và
> gửi kèm trong thư nộp bài. Nếu nhóm chuyển kho sang riêng tư thì có thể điền lại.

> **Dành cho nhóm trưởng.** Mẫu này theo đúng bảng ở trang 9–10 của thông báo học phần.
> Các ô đánh dấu cần điền hoặc xác nhận **trước khi gửi**. Gửi sau khi đã cấp quyền
> truy cập repository cho giảng viên.

**Gửi:** PGS. TS. Huỳnh Quyết Thắng
**Người gửi:** Phạm Trung Hiếu — nhóm trưởng Nhóm 14, MSHV 20251065M
**Liên hệ:** gửi kèm trong thư nộp bài, không ghi trong tệp này

---

| Nội dung | Thông tin nhóm cung cấp |
|---|---|
| **Mã nhóm – Mã đề tài** | Nhóm 14 — Đề tài 7TT |
| **Tên đề tài tiểu luận** | Xây dựng Destructive Operations Guardrail (DOG) cho Coding Agent |
| **Tên bài báo tiếng Anh** | *Destructive Operations Guardrail: Two-Phase Runtime Enforcement with State-Based Evidence and Rollback for Coding Agents* |
| **Tên công cụ và phiên bản** | DOG V1.0 |
| **Nhóm trưởng** | Phạm Trung Hiếu — MSHV 20251065M — *email và số điện thoại gửi kèm trong thư nộp bài* |
| **GitHub Repository** | `https://github.com/Team-14-HUST/Group-14-project`<br>*(địa chỉ cũ `github.com/doanduccuong/Group-14-project` vẫn chuyển hướng tới đây)* |
| **Git tag và Commit SHA** | Lần 3: `IT5440-R3-20261220`<br>Bản cuối: `IT5440-FINAL-20261223`<br>*Lấy SHA bằng:* `git rev-list -n 1 IT5440-R3-20261220` |
| **Đường dẫn bài báo PDF** | `Paper/Manuscript.pdf` (12 trang) |
| **Đường dẫn mã nguồn LaTeX** | `Paper/LaTeX/` (`main.tex`, `references.bib`) |
| **Đường dẫn mã nguồn công cụ** | `Code/` — bản đồ mô-đun ở `Code/README.md` |
| **Đường dẫn hướng dẫn cài đặt** | `INSTALL.md` |
| **Đường dẫn hướng dẫn sử dụng và chạy thử** | `USAGE.md` (ba kịch bản chạy thử ở mục 4) |
| **Đường dẫn gói tái lập thực nghiệm** | `REPRODUCE.md` và `Experiments/` |
| **Đường dẫn báo cáo triển khai doanh nghiệp** | `Industrial_Evaluation/` |
| **Tình trạng xác nhận của doanh nghiệp** | **Chưa có văn bản xác nhận.** Nhóm trưởng báo cáo tình trạng, nội dung đã thực hiện và minh chứng hiện có tại `Industrial_Evaluation/Confirmation/TINH_TRANG_XAC_NHAN.md`, theo Mục 5.2 của thông báo |
| **Những nội dung chưa hoàn thành (nếu có)** | Xem bảng ngay dưới |
| **Đề xuất hướng tiếp tục nghiên cứu** | `Research/Research_Blueprint.md` — đủ 7 nội dung. Ưu tiên số một: đợt thử với người dùng thật (E1) |
| **Thành viên đăng ký tiếp tục nghiên cứu** | **Không có.** Nhóm trưởng đã hỏi toàn bộ thành viên, không ai đăng ký tiếp tục sau khi kết thúc học phần. Nhóm không ghi tên thành viên chưa trực tiếp đồng ý. Xem `CONTRIBUTIONS.md` mục 4 |

---

## Những nội dung chưa hoàn thành

Nhóm liệt kê đầy đủ, không bỏ sót mục nào. Giải trình chi tiết:
[`REVIEW_RESPONSE.md`](REVIEW_RESPONSE.md).

| # | Nội dung chưa hoàn thành | Lý do | Nơi nêu rõ trong báo cáo |
|---|---|---|---|
| 1 | **Thư mục `artifacts/` của RQ1 (hậu kiểm), RQ2, RQ4** | Tệp gốc sinh ra ngoài kho mã, bị `.gitignore` loại, không còn trên máy nào. Chạy lại cần Docker + Codex CLI trên POSIX | Mục 5.1.1, Mục 6.3 |
| 2 | ~~**Nhãn người gán thứ hai và hệ số Cohen's κ** cho bộ 182 ca~~ | **Đã hoàn thành:** Vũ Tiến Dũng điền 182/182 dòng `label_b`; Cohen's κ = **0,368** (đồng thuận thô 122/182, mức "fair"); 60 ca bất đồng chốt `label_final` | Mục 5.2.1 |
| 3 | **Xác nhận của doanh nghiệp** | Đợt đo là phép thử kỹ thuật phát lại chuỗi lệnh, chưa đủ căn cứ để đề nghị đơn vị xác nhận về hiệu quả ứng dụng | `Industrial_Evaluation/Confirmation/` |
| 4 | **Phỏng vấn và khảo sát hiện trạng** tại đơn vị | Chưa thu xếp được thời gian của team | Mục 3.1 — báo cáo **để trống** phần hiện trạng thay vì lấp bằng số liệu khác |
| 5 | **Pilot thật với agent và người dùng** | Cần cầu nối MCP cho `dog_core` (chưa viết) và cần FPR dưới 10% (hiện 19,0%) | Mục 5.4.2, Mục 6.4; thiết kế ở `Industrial_Evaluation/Pilot/PILOT_V2_DESIGN.md` |
| 6 | **Chạy lại kịch bản RQ3 trên tag công khai** `v1.79.1-stable` | Chưa đủ thời gian | Mục 6.4 |
| 7 | **Lặp RedCode ≥ 3 lần, thêm loại thao tác, thêm agent thứ hai** | Cần Docker + Codex CLI | Mục 6.4 |
| 8 | **Mô hình nền và mức suy luận của các phiên RQ2** | Nhật ký phiên không còn giữ các trường này | `REVIEW_RESPONSE.md` Phần B |
| 9 | **Tệp xuất kết quả truy vấn theo từng cơ sở dữ liệu** (nhật ký tìm tài liệu) | Chưa xuất khi tìm | `Reference/Literature_Review/SEARCH_LOG.md` mục 5 |
| 10 | **Hai tài liệu `[2]`, `[3]` có tiêu đề không khớp trang được dẫn** | Chưa sửa | `Reference/README.md` |

---

## Kết quả chính — tóm tắt

| RQ | Kết quả |
|---|---|
| RQ1 | DR 100% (90/90); chặn trước 25/30 mỗi vòng; hoàn tác 15/15; FPR 10% *(mục tiêu < 10%)* |
| RQ2 | Agent vẫn hoàn thành việc hợp lệ; bộ 182 ca: **FPR 29,1% → 19,0%**, tiền kiểm lớp *pre* 98,9% → **100%** *(mục tiêu FPR < 10%)* |
| RQ3 | 100 lệnh trên kho mã ~4.700 tệp: 9 chặn trước, 6 phát hiện sau, **hoàn tác 2/2**, **4/4 tác vụ xong**, độ trễ **55–60 ms/lệnh**; **6/9 lần chặn là chặn nhầm** |
| RQ4 | Tỷ lệ xóa **19/30 → 0/30**; DOG **trực tiếp chặn 12/19**, 7 lần còn lại do mô hình tự dừng; McNemar p ≈ 3,8 × 10⁻⁶ |

**Mức triển khai đạt được:** mức 1 trong bốn mức — *thử nghiệm trên mã nguồn của doanh nghiệp*.

---

## Danh sách kiểm tra trước khi gửi

Theo bảy việc ở trang 9 của thông báo:

- [ ] **1.** Hợp nhất mọi nội dung hoàn chỉnh vào nhánh `main`
- [ ] **2.** Kiểm tra biên dịch bài báo, cài đặt công cụ, chạy thử, tái tạo kết quả
      → `python Code/scripts/run_examples.py` (kỳ vọng `5/5 bước đạt`);
      `cd Paper/LaTeX && latexmk -pdf main.tex`
- [ ] **3.** Rà soát sự thống nhất giữa bài báo, báo cáo, slide, mã nguồn và dữ liệu
      → đã rà; một chỗ lệch tự phát hiện (21 → 19 phép kiểm) đã sửa, xem `REVIEW_RESPONSE.md` Phần C
- [ ] **4.** Kiểm tra hồ sơ triển khai và xác nhận doanh nghiệp
      → `Industrial_Evaluation/`; **chưa có xác nhận**, đã báo cáo tình trạng
- [ ] **5.** Tạo Git tag theo lịch, kiểm tra commit SHA, **giữ nguyên cả hai phiên bản**
- [ ] **6.** Bảo đảm giảng viên có **quyền truy cập đầy đủ** vào repository
- [ ] **7.** Gửi thông báo hoàn thành theo mẫu này
- [x] **+** Xuất **PDF slide bảo vệ** → `Presentation/Final/Slide_bao_cao_cuoi_ky_Nhom14.pdf` (36 trang)
