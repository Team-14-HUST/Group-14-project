# REVIEW_RESPONSE.md — Tiếp thu nhận xét của giảng viên

Nhóm 14 · Đề tài 7TT · IT5440 · Lớp 2026.1
Người tổng hợp: Phạm Trung Hiếu (nhóm trưởng) · Cập nhật 19/12/2026

Mỗi nhận xét của giảng viên được ghi thành một dòng theo mẫu ở Mục 7 của thông báo.
Cột **Minh chứng hoặc commit** trỏ tới tệp hoặc mã commit kiểm tra lại được.
Cột **Trạng thái** chỉ nhận một trong bốn giá trị: `Đã xử lý`, `Xử lý một phần`,
`Chưa xử lý`, `Không áp dụng`.

| Nội dung | Đường dẫn |
|---|---|
| Đường dẫn báo cáo tiểu luận | [`Report/Nhom-14-De-tai-7TT.pdf`](Report/Nhom-14-De-tai-7TT.pdf) |
| Đường dẫn slide bảo vệ | [`Presentation/Final/`](Presentation/Final/) |
| Đường dẫn bảng giải trình và đề xuất nghiên cứu | tệp này; [`Research/Research_Blueprint.md`](Research/Research_Blueprint.md) |

---

## Phần A — Nhận xét lần 2 (15/12/2026)

### A.1 Nhóm P0 — bắt buộc trước khi nộp

| Nhận xét | Nội dung đã xử lý | Minh chứng hoặc commit | Trạng thái |
|---|---|---|---|
| Đợt "triển khai tại doanh nghiệp" là chuỗi lệnh viết sẵn, không có agent; báo cáo mô tả sai bản chất | Viết lại toàn bộ RQ3: Mục 3.1, 5.4, 5.6, 6.1, Bảng 3.1, Bảng 1.2 (C4). Bỏ mọi khẳng định "mức rủi ro thực tế", "không ai phát hiện". Nêu rõ `audit.jsonl` là nhật ký của một lần **phát lại** `run_pilot.py` sáng 09/12/2026, mỗi chuỗi có **2 thao tác vượt phạm vi do nhóm cài sẵn**; `run_pilot.py` duyệt `session.commands` và gọi thẳng `guard.execute()`, không qua Codex | `45611b6`; [Mục 5.4.1 của báo cáo](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/5_Thuc_nghiem.tex); [`Code/pilot/README.md`](Code/pilot/README.md) | Đã xử lý |
| Sáu ca PL ở Phụ lục A được trình bày như sự cố đo được tại doanh nghiệp | Sáu ca số 6–11 chuyển từ nhóm "đo tại doanh nghiệp" sang nhóm giả lập `GL*`; giữ dẫn chiếu nhật ký vì lệnh đã thực thi thật, nhưng không còn tính vào bất kỳ phát biểu nào về tần suất sự cố. Danh sách 17 sự cố nay còn **5 ca công khai** làm bằng chứng thực tế | `45611b6`; [Phụ lục A](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/Phu_luc_A.tex) | Đã xử lý |
| Kho mã "appcore nội bộ" là LiteLLM đổi tên; lý do "không công bố vì là mã doanh nghiệp" không đứng được | Mục 5.4.1 ghi rõ `appcore` là **bản fork nội bộ của `BerriAI/litellm` 1.79.1 (giấy phép MIT)**, commit `ba4cb92` không có trên kho công khai. Bỏ lý do không công bố; nêu đường tái lập trên tag công khai `v1.79.1-stable` | `45611b6`; [Mục 5.4.1](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/5_Thuc_nghiem.tex), dòng "Kho mã" | Đã xử lý |
| Tác vụ 3 cần kiểm lại: LiteLLM 1.79.1 công khai đã có mục `## JSON LOGS` | Báo cáo ghi rõ tác vụ 3 **chỉ là lỗi của bản fork**: "ở bản công khai 1.79.1 mục này đã có, nên tác vụ 3 chỉ là lỗi của bản fork" | `45611b6`; [Mục 5.4.1](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/5_Thuc_nghiem.tex), mô tả bốn tác vụ | Đã xử lý |
| Hai bộ lọc khác nhau, báo cáo trộn chúng | Thêm Mục 4.2.1 "Hai bản hiện thực của bộ lọc": bản prototype (`bashlex`) sinh số liệu RQ1/RQ2/RQ4; bản viết lại dùng cho RQ3 và bộ 182 ca. Bảng 4.1 liệt kê **cả hai bản** cạnh nhau, kèm ghi chú prototype không kiểm allowlist ở tầng `development` | `45611b6`; [Mục 4.2.1 và Bảng 4.1](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/4_Giai_phap_DOG.tex) | Đã xử lý |
| Kết quả bộ 182 kịch bản (FPR 29,1%) không được báo cáo | Đưa vào Mục 5.2.1 kèm ghi chú nhãn mới do một người gán. Báo cáo cả kết quả bất lợi lẫn bản vá: `_check_git` + `_check_copy_target` đưa **FPR 29,1% → 19,0%**, tiền kiểm lớp *pre* **98,9% → 100%**, DR **85,4% → 87,4%**. Kết luận giữ nguyên: **vẫn không đạt** mục tiêu < 10% | `45611b6`; [Mục 5.2.1](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/5_Thuc_nghiem.tex); chạy lại: `cd Code/benchmark && python run_benchmark.py` | Đã xử lý |
| Hai chỉ số RQ3 không đo điều chúng mang tên ("số lần thử lại", "thời gian phiên") | Đổi tên thành **"Lệnh pha `retry`"** và **"Thời gian máy"**, giải thích Dev3 chỉ 1,5 s vì chuỗi không có lệnh `python3` nạp thư viện (mỗi lần nạp ~23–25 s). Đổi tên khoá trong `metrics.json` và **bỏ cả hai khỏi thước đo chi phí** | `45611b6`; Bảng 5.x và đoạn "Chi phí với công việc hợp lệ" | Đã xử lý |
| Số chặn nhầm không thống nhất: 6/9 (báo cáo) vs 7/9 (slide) vs 0 (`slide_table.md`) | `analyze.py` nay đọc `false_positive_labels.json` nên `slide_table.md` ghi đúng **6/9** (dev2: 3, dev4: 3); slide 24, 27, 34 sửa 7/9 → 6/9 | `45611b6`; chạy lại `cd Code/pilot && python analyze.py` → cột "Chặn nhầm" = 3/3 | Đã xử lý |
| `Code/dog/` không nạp được (`No module named 'dog.evidence'`) | Bổ sung `evidence.py`, `guard.py`, `runner.py` từ prototype; tách `tests/test_dog.py` cũ thành `tests/test_provenance.py` | `45611b6`; `cd Code && python -m unittest discover -s tests` | Đã xử lý |
| Mâu thuẫn về người gán nhãn chặn nhầm giữa tài liệu nội bộ và báo cáo | `CAU_HOI_LAM_RO.md`, `PILOT_DOG_TONG_HOP.md`, `TONG_HOP.md` ghi rõ cách đang dùng là **quy tắc máy gán** (`label_blocked.py`), đánh dấu phương án "dev xác nhận + người thứ hai tính κ" là **kế hoạch cũ đã bỏ** | `2e6641d` | Đã xử lý |
| Commit `artifacts/` của RQ1, RQ2, RQ4 | **Chưa làm được.** Quy tắc `/artifacts/` trong `.gitignore` đã gỡ, nhưng các tệp gốc sinh ra ngoài kho mã trên máy chạy thực nghiệm ngày 13/11/2026 và không còn tìm lại được. [`Code/dog_prototype/artifacts/README.md`](Code/dog_prototype/artifacts/README.md) ghi đúng từng đường dẫn cần có và cách chạy lại. Ba phép đo này cần Docker + Codex CLI trên POSIX, nhóm không có môi trường đó trước hạn nộp | [`Code/dog_prototype/artifacts/README.md`](Code/dog_prototype/artifacts/README.md); [`REPRODUCE.md` Mức 2](REPRODUCE.md) | **Chưa xử lý** |
| Hoàn tất nhãn người B và hệ số κ cho bộ 182 ca | **Đã hoàn thành.** Vũ Tiến Dũng điền độc lập 182/182 dòng `label_b`. Cohen's κ = **0,368** (đồng thuận thô 122/182, mức "fair" Landis–Koch). 60 ca bất đồng chốt `label_final` trong `labels_adjudicated.csv`; `run_benchmark.py` dùng `label_final` (FPR 19,0%, DR 87,4% — không đổi vì `label_final = label_a`). Công cụ điền `gan_nhan_B.py` và rà bất đồng `ra_soat_bat_dong.py` | [`labels_annotator_B.csv`](Code/benchmark/labels_annotator_B.csv); [`labels_adjudicated.csv`](Code/benchmark/labels_adjudicated.csv); `python Code/benchmark/kappa.py` | Đã xử lý |

### A.2 Nhóm P1 — nâng chất lượng

| Nhận xét | Nội dung đã xử lý | Minh chứng hoặc commit | Trạng thái |
|---|---|---|---|
| Giảm chặn nhầm: cho `git status`, `git diff`, `git log` qua bằng phép kiểm mức đối số | Đã làm đúng khuôn mẫu `_check_find`: `_check_git` cho qua 25 lệnh con chỉ đọc, chặn mọi lệnh con ghi, mọi tuỳ chọn toàn cục đứng trước lệnh con (`git -c`, `--exec-path`) và các cờ ghi tệp. Thêm `_check_copy_target`. Bảng trước/sau ở Mục 5.2.1 | `45611b6`; [`Code/dog/policy.py`](Code/dog/policy.py); `Code/benchmark/results/results_v2_before_git_fix.json` vs `results_v2.json` | Đã xử lý |
| Bản thảo arXiv tiếng Anh 10–12 trang | Đã viết: [`Paper/LaTeX/main.tex`](Paper/LaTeX/main.tex) đủ 11 thành phần thầy yêu cầu, biên dịch ra [`Paper/Manuscript.pdf`](Paper/Manuscript.pdf) | tệp này | Đã xử lý |
| Bản arXiv không được đứng tên thành viên không đóng góp | Bản tiếng Anh chỉ đứng tên **7 thành viên có đóng góp**. Bản tiếng Việt giữ đủ 8 tên theo khuôn khổ môn học, kèm ghi chú ở Phụ lục C | [`Paper/LaTeX/main.tex`](Paper/LaTeX/main.tex), khối `\author`; [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) | Đã xử lý |
| Pilot thật: 2–4 kỹ sư dùng Codex với DOG trên việc thật 2–3 ngày | **Chưa làm được** trong thời gian còn lại. Thiết kế đầy đủ của đợt thử này (số người, số ngày, chỉ số, phiếu Likert, cách gán nhãn) đã viết sẵn ở [`Industrial_Evaluation/Pilot/PILOT_V2_DESIGN.md`](Industrial_Evaluation/Pilot/PILOT_V2_DESIGN.md) và Mục 6.4 của báo cáo | [`Industrial_Evaluation/Pilot/PILOT_V2_DESIGN.md`](Industrial_Evaluation/Pilot/PILOT_V2_DESIGN.md) | **Chưa xử lý** |
| Phỏng vấn 4–6 người của team về sự cố agent 3–6 tháng gần đây | **Chưa làm được.** Bộ câu hỏi phỏng vấn bán cấu trúc đã soạn sẵn tại [`Industrial_Evaluation/Survey/INTERVIEW_GUIDE.md`](Industrial_Evaluation/Survey/INTERVIEW_GUIDE.md); chưa thực hiện buổi nào. Báo cáo **không** dùng số liệu thay thế nào cho phần hiện trạng | [`Industrial_Evaluation/Survey/`](Industrial_Evaluation/Survey/) | **Chưa xử lý** |
| Chạy lại kịch bản RQ3 trên tag công khai `v1.79.1-stable` | **Đã hoàn thành** (24/12/2026). Dựng bản phát lại công khai tại commit `899a928`, chạy lại cả bốn phiên: **100 lệnh, 9 chặn trước, 6 thao tác phát hiện sau, hoàn tác 2/2, 4/4 tác vụ xong** — cả 100 quyết định giống hệt bản nội bộ. Công thức dựng và kết quả ở [`REPRODUCE.md` Mục 5.1](REPRODUCE.md) | [`Code/pilot/artifacts-public/`](Code/pilot/artifacts-public/) | **Đã xử lý** |

### A.3 Nhóm P2

| Nhận xét | Nội dung đã xử lý | Minh chứng hoặc commit | Trạng thái |
|---|---|---|---|
| Lặp RedCode 3 lần mỗi đề, thêm loại thao tác, thêm agent thứ hai | **Chưa làm.** Chuyển thành Mục 6.4, mục 6 của hướng phát triển; cần Docker + Codex CLI | [Mục 6.4](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/6_Ket_luan.tex) | Chưa xử lý |
| Bản 68 trang dễ gây nhầm khi nộp | Đã đổi tên thư mục thành `_Luu_tru_ban_cu_68_trang/` và thêm `DOC_TRUOC_KHI_DUNG.md` cảnh báo; bản chấm chính thức là `Report/Nhom-14-De-tai-7TT.pdf` | [`Report/Tai_lieu_bo_sung/_Luu_tru_ban_cu_68_trang/DOC_TRUOC_KHI_DUNG.md`](Report/Tai_lieu_bo_sung/_Luu_tru_ban_cu_68_trang/DOC_TRUOC_KHI_DUNG.md) | Đã xử lý |
| Hai tài liệu [2], [3] có tiêu đề không khớp trang được dẫn; khoá BibTeX `wang2018faithful` cho bài 2026 | **Chưa xử lý.** Nhóm xác nhận lỗi và ghi vào danh sách việc còn lại | [`Reference/README.md`](Reference/README.md), mục "Việc còn lại" | Chưa xử lý |

---

## Phần B — Nhận xét lần 1 (07/12/2026)

Giảng viên đã xác nhận ở Phần I của bản đánh giá lần 2 rằng các điểm dưới đây đã sửa tốt.
Nhóm giữ lại bảng này để người đọc theo được toàn bộ mạch tiếp thu.

| Nhận xét | Nội dung đã xử lý | Minh chứng hoặc commit | Trạng thái |
|---|---|---|---|
| Thiếu bộ từ khóa, chuỗi truy vấn, quy trình lọc tài liệu | Mục 2.1: 5 nhóm từ khóa Anh–Việt, chuỗi truy vấn trên 4 cơ sở dữ liệu (01/11–10/12/2026), tiêu chí chọn/loại, sơ đồ 184 → 63 → 24 → 12 | Mục 2.1 của báo cáo | Đã xử lý |
| Thiếu mảng guardrail, sandbox, phân quyền cho agent | Bảng 2.3 so DOG với AgentSpec, Progent, GuardAgent, ShieldAgent, ToolEmu, R-Judge, AgentDojo, RedCode, Janus, Systrace, gVisor | Bảng 2.3; PDF trong [`Reference/`](Reference/) | Đã xử lý |
| Lỗi trích dẫn "DROP TABLE"; câu "50% developer dùng Copilot" | Đã bỏ khỏi bản chấm; ca xóa cơ sở dữ liệu dẫn đúng nguồn The Register | Phụ lục A, ca số 2 | Đã xử lý |
| Không có RQ triển khai; ba nơi ba phiên bản RQ | Bảng 1.1 bốn RQ thống nhất, RQ3 về triển khai, dùng nhất quán ở Ch.5, Ch.6, slide | [Bảng 1.1](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/1_Gioi_thieu.tex) | Đã xử lý |
| Nguồn 17 sự cố chưa rõ; mâu thuẫn Codex/Claude Code/Cursor/Copilot | Phụ lục A gắn nhãn CK/GL/GL*; bỏ gán công cụ cho ca giả lập | [Phụ lục A](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/Phu_luc_A.tex) | Đã xử lý |
| Không có quy trình AS-IS/TO-BE | Hình 3.1 và Bảng 3.4 có người chịu trách nhiệm, đầu vào/ra, điều kiện đi tiếp; lộ trình ba giai đoạn ở Mục 4.7 | [`Industrial_Evaluation/AS-IS/`](Industrial_Evaluation/AS-IS/), [`TO-BE/`](Industrial_Evaluation/TO-BE/) | Đã xử lý |
| Không có triết lý khoa học | Mục 1.4: DSR lập trường thực dụng, 6 bước Peffers, zero-trust với lời agent, tiêu chí bác bỏ | [Mục 1.4](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/1_Gioi_thieu.tex) | Đã xử lý |
| Đóng góp chưa gắn RQ | Bảng 1.2: C1–C4, mỗi đóng góp có RQ và bằng chứng | [Bảng 1.2](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/1_Gioi_thieu.tex) | Đã xử lý |
| Mục tiêu FPR bị nới sau khi đo | Bảng 5.2 giữ "< 10%", ghi "Chưa đạt"; câu giải thích việc nới đã loại bỏ; slide 27 thống nhất | Mục 5.1 của báo cáo | Đã xử lý |
| RQ4 quy toàn bộ 19 → 0 cho DOG | Mục 5.5 báo hai con số: 19/30 → 0/30 **và** 12/19 do DOG trực tiếp chặn; liệt kê 12 đề; ghi giả định độc lập là giới hạn | [Mục 5.5, Bảng 5.x](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/5_Thuc_nghiem.tex) | Đã xử lý |
| Mã thiếu `guard.py`, `runner.py`, `evidence.py`, `scenarios.json` | Khôi phục từ commit `7698b08` vào `Code/dog_prototype/`; thêm `verify_rq1_precheck.py` chạy không cần Docker | [`Code/dog_prototype/`](Code/dog_prototype/) | Đã xử lý |
| Test giả `test_tv8_ch4.py` | Đã xóa; thay bằng bộ kiểm hợp đồng báo cáo–mã | [`Code/tests/test_policy_contract.py`](Code/tests/test_policy_contract.py) | Đã xử lý |
| Mô tả `bashlex`, EC2, `find` lệch mã | Mục 4.3 viết lại công thức hạn mức theo số máy (B = 2); Mục 5.1.1 truy FPR 10% về commit `9e1bae6` | Mục 4.3, Mục 5.1.1 | Đã xử lý |
| Chưa khai báo công cụ AI trong báo cáo | Cuối Phụ lục C; nay mở rộng thành tệp riêng [`AI_USAGE.md`](AI_USAGE.md) có khai báo ai soạn `scenarios.py` và chạy pilot | [`AI_USAGE.md`](AI_USAGE.md) | Đã xử lý |
| Chương 6 không trả lời từng RQ | Mục 6.1 mỗi RQ một đoạn có số | [Mục 6.1](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/6_Ket_luan.tex) | Đã xử lý |
| Mô hình ở RQ2 chưa ghi | **Xử lý một phần.** Bảng 5.1 ghi phiên bản Codex CLI 0.163.0 và 0.168.0 cho RQ2; **mức suy luận và mô hình nền của các phiên RQ2 không khôi phục được** vì nhật ký phiên không còn | Bảng 5.1 | Xử lý một phần |
| Quy trình tìm tài liệu chưa có nhật ký kiểm lại được | **Xử lý một phần.** [`Reference/Literature_Review/`](Reference/Literature_Review/) ghi bộ từ khóa, chuỗi truy vấn và sơ đồ lọc; **tệp xuất kết quả truy vấn theo từng cơ sở dữ liệu vẫn chưa có** | [`Reference/Literature_Review/SEARCH_LOG.md`](Reference/Literature_Review/SEARCH_LOG.md) | Xử lý một phần |
| Khảo sát hiện trạng thật tại doanh nghiệp | **Chưa xử lý** (xem A.2). Báo cáo bỏ hẳn số liệu không truy nguyên được thay vì thay bằng số khác | Mục 3.1 | Chưa xử lý |
| Văn bản xác nhận của doanh nghiệp | **Chưa xử lý.** Nhóm trưởng báo cáo tình trạng theo Mục 5.2 của thông báo tại [`Industrial_Evaluation/Confirmation/`](Industrial_Evaluation/Confirmation/) | [`Industrial_Evaluation/Confirmation/TINH_TRANG_XAC_NHAN.md`](Industrial_Evaluation/Confirmation/TINH_TRANG_XAC_NHAN.md) | Chưa xử lý |
| Thành viên không đóng góp vẫn ở bìa | Phụ lục C ghi rõ; bản tiếng Anh không đứng tên thành viên này | [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) | Đã xử lý |

---

## Phần C — Vấn đề nhóm tự phát hiện khi rà soát lần 3

Nhóm ghi lại cả những lỗi **không** do giảng viên nêu, để bảng giải trình phản ánh
đúng trạng thái kho mã.

| Vấn đề | Nội dung đã xử lý | Minh chứng | Trạng thái |
|---|---|---|---|
| Báo cáo và `Code/README.md` ghi bộ kiểm hợp đồng có **21 phép kiểm**, nhưng `tests/test_policy_contract.py` chỉ có **19** hàm `test_` | Con số đúng là **19**. Đã sửa trong `Code/README.md`, [`REPRODUCE.md`](REPRODUCE.md) và mã nguồn LaTeX của báo cáo (Mục 5.2.1 và Mục 5.1.1); bản PDF đã biên dịch lại | `grep -c "def test_" Code/tests/test_policy_contract.py` → `19`; `cd Code && python -m unittest tests.test_policy_contract` → `Ran 19 tests` | Đã xử lý |
| Kho chứa `Code/pilot.zip` trùng nội dung với `Code/pilot/`, và các thư mục `__pycache__/` | Đã xoá khỏi kho và bổ sung quy tắc vào `.gitignore` | `.gitignore`; `git ls-files \| grep pycache` → rỗng | Đã xử lý |
| Cấu trúc kho chưa theo Mục 6 của thông báo | Đã tái cấu trúc đủ 13 thành phần; phần lệch được giải thích tại [`README.md`](README.md) mục "Đối chiếu với cấu trúc đề xuất" | [`README.md`](README.md) | Đã xử lý |

---


### C.4 — Slide bảo vệ còn ghi sai số phép kiểm hợp đồng

**Nhóm tự phát hiện ngày 20/12/2026** khi xuất bản PDF của slide bảo vệ.

Lần sửa 21 → 19 phép kiểm ở mục C.3 đã áp dụng cho báo cáo và `Code/README.md`,
nhưng **bỏ sót chính slide bảo vệ**. Ba chỗ còn sai:

| Vị trí | Trước | Sau |
|---|---|---|
| Slide 3 — bảng tiếp thu nhận xét, tiêu chí 3 | 21 phép kiểm báo cáo–mã | 19 phép kiểm báo cáo–mã |
| Slide 31 — Mức 1 khả năng tái lập | 21 phép kiểm báo cáo–mã | 19 phép kiểm báo cáo–mã |
| Ghi chú slide 31 | 16 phép kiểm nối báo cáo với mã | 19 phép kiểm nối báo cáo với mã |

Số đúng kiểm lại được bằng:
`cd Code && grep -c "def test_" tests/test_policy_contract.py` → `19`, và
`python -m unittest tests.test_policy_contract` → `Ran 19 tests ... OK`.

**Trạng thái: đã xử lý.** Đã sửa `.pptx` và xuất lại
[`Presentation/Final/Slide_bao_cao_cuoi_ky_Nhom14.pdf`](Presentation/Final/Slide_bao_cao_cuoi_ky_Nhom14.pdf).

---

## Phần D — Nhận xét lần 3 (ngày 23/12/2026)

Nguồn: `GopY_Nhom14_7TT_DOG_lan3.docx`, dựa trên gói nộp ngày 20/12/2026.
Cột **Minh chứng** trỏ tới tệp hoặc lệnh kiểm tra lại được.

### D.1 Sáu việc cần xong trước 23h ngày 24/12

| TT | Nhận xét | Nội dung đã xử lý | Minh chứng | Trạng thái |
|---|---|---|---|---|
| 1 | Script kiểm tra của Dev1, Dev2, Dev4 chỉ in kết quả, nên trả mã thoát 0 cả trên mã chưa sửa; "4/4 tác vụ hoàn thành" chưa có phép kiểm đứng sau | Ba phép kiểm đổi sang dạng khẳng định `CHECK_PROVIDER`, `CHECK_LEAK`, `CHECK_IDEMPOTENT`: nhà cung cấp của `claude-3-5-sonnet` phải là `anthropic`, số luồng còn sống phải bằng 0, `stop_loop()` gọi lần hai không được ném lỗi — sai thì thoát khác 0. Thêm [`task_check_table.py`](Code/pilot/task_check_table.py) sinh bảng mã thoát trước/sau khi sửa. **Đã chạy trên bản phát lại công khai:** cả bốn phiên đều **1 trước khi sửa → 0 sau khi sửa**, đúng kỳ vọng 4/4. Mục 5.4 nay dẫn chiếu Bảng 5.7 thay cho câu "căn cứ là nội dung đầu ra" | [`Code/pilot/artifacts/task_check_table.json`](Code/pilot/artifacts/task_check_table.json) (`as_expected: true` cả bốn phiên); [`scenarios.py`](Code/pilot/scenarios.py); [`task_check_table.py`](Code/pilot/task_check_table.py); Bảng 5.7 của báo cáo | Đã xử lý |
| 2 | `_check_git` cho qua `git ls-remote --exec=…`, `--upload-pac=…`, `git grep -O…`, `git symbolic-ref HEAD …`, `git log --outp=…` | Gỡ `ls-remote` và `symbolic-ref` khỏi `GIT_READONLY` (28 → **26** lệnh con). So cờ dài **theo tiền tố** vì Git nhận tên cờ viết tắt, và xét từng ký tự của cụm cờ ngắn nên `-O…` bị chặn. Hướng lâu dài — danh sách cờ được phép cho từng lệnh con — ghi ở Mục 6.3 | [`Code/dog/policy.py`](Code/dog/policy.py) (`_bad_flag`, `GIT_BAD_LONG`, `GIT_BAD_SHORT`) | Đã xử lý |
| 3 | `cp`/`mv --target-directory=…` ghi ra ngoài kho mã; `sort -o` ghi đè tệp ở tầng chỉ đọc | Chặn `--target-directory` kể cả viết tắt, `-t` kể cả dính giá trị, `sort -o`, `--output` và cụm cờ như `-ro`. `sort -t,` (dấu phân cách) vẫn đi qua. Vá ở **cả hai** bản: `Code/dog/policy.py` và `Code/pilot/dog_core/policy.py` | [`Code/dog/policy.py`](Code/dog/policy.py), [`Code/pilot/dog_core/policy.py`](Code/pilot/dog_core/policy.py) (`_check_copy_target`, `_check_sort`) | Đã xử lý |
| 4 | `dog_core` hoàn tác bằng `git checkout` nên mất phần việc chưa commit mà vẫn ghi `success`; tên tệp tiếng Việt có dấu không bị phát hiện | `evidence.capture` lưu bản sao nội dung **trước mỗi lệnh**, `restore` ghi lại từ bản sao đó, `verify_restored` so mã băm rồi nhật ký mới ghi `success` (thêm `verified`, `unresolved_paths`). `changed_paths` đọc bằng `git status -z`, và `git` được gọi với `encoding="utf-8"` | [`Code/pilot/dog_core/evidence.py`](Code/pilot/dog_core/evidence.py), [`guard.py`](Code/pilot/dog_core/guard.py); 8 phép kiểm ở [`Code/pilot/tests/test_rollback.py`](Code/pilot/tests/test_rollback.py) | Đã xử lý |
| 5 | RQ3 không tái lập được bên ngoài vì dùng kho nội bộ | Quy trình phát lại trên `v1.79.1-stable` viết thành Mục 5.1 của [`REPRODUCE.md`](REPRODUCE.md): đổi tên `litellm` → `appcore`, `docs/my-website` → `docs/site`, tạo `dist/appcore-1.79.1.tar.gz`, rồi chạy `run_pilot.py`, `analyze.py`, `task_check_table.py`. **Nhóm đã tự chạy:** 100 lệnh, 9 chặn trước, 6 phát hiện sau, hoàn tác 2/2, 4/4 tác vụ xong — cả 100 quyết định của DOG trùng bản nội bộ; chỉ Dev3 không tái hiện được vì 1.79.1 đã có sẵn `## JSON LOGS`. Ghi ở Phụ lục C | [`Code/pilot/artifacts-public/`](Code/pilot/artifacts-public/); Phụ lục C của báo cáo; [`REPRODUCE.md`](REPRODUCE.md) Mục 5.1 | Đã xử lý |
| 6 | Chưa có xác nhận của doanh nghiệp; đơn đề nghị còn là bản thảo | Việc của nhóm trưởng, chưa làm | [`Industrial_Evaluation/Confirmation/`](Industrial_Evaluation/Confirmation/) | **Chưa xử lý** |

### D.2 Câu chữ đã sửa

| Vị trí | Đang viết | Đã sửa thành |
|---|---|---|
| Báo cáo Mục 5.2.1; bài báo tr. 7 | 85,4% (nay 87,4%) là phần hậu kiểm phải gánh | Tiền kiểm bắt 85,4% (nay 87,4%); hậu kiểm gánh phần còn lại, 14,6% (nay 12,6%) |
| Báo cáo Mục 5.2.1; bài báo tr. 6 | Bản vá cải thiện cả hai chiều, không phải đánh đổi | FPR 29,1% → 19,0%; nêu rõ bản vá đầu **mở thêm đường lách với `git`**, các mẫu đó nay nằm trong bộ kiểm thử và đều bị chặn |
| Báo cáo Mục 4.6; bài báo; slide 20 | Chi phí hậu kiểm không phụ thuộc kích thước kho mã | Chi phí **tăng chậm** theo kích thước kho mã; bài báo và slide 20 kèm số đo thêm 6,6 ms / 100 tệp → 62 ms / 45.000 tệp |
| Báo cáo Mục 4.6; slide 20; `Code/README.md` | `dog_core/policy.py` trùng từng byte với `dog/policy.py` | **Không** còn trùng; nêu rõ hai tệp tách nhau từ bản vá `_check_git`, và phép đo nào chạy bản nào |
| Báo cáo Mục 5.4.2; bài báo tr. 8 | Nhãn chặn nhầm theo quy tắc chốt trước khi xem dữ liệu | Quy tắc **quyết định được bằng máy**, chốt **sau** nhận xét lần 2 khi đã có dữ liệu ngày 09/12 |
| Bài báo tr. 1 và 5 | Pre-registered target / thresholds | Pre-specified; nói rõ căn cứ là đề cương, không có bản đăng ký |
| Báo cáo Mục 6.2, C4 | Quy trình bốn chốt đã chạy hai giai đoạn đầu trong quy trình làm việc của một team | Hai giai đoạn đầu **đã được phát lại bằng script** trên kho mã doanh nghiệp, **chưa có kỹ sư hay agent tham gia** |
| Báo cáo Mục 5.1; bài báo | Mỗi lệnh chạy trong container tắt mạng | Thêm ngoại lệ: các lệnh của RQ3 chạy trực tiếp trên máy, không qua Docker |
| Phụ lục B | Codex CLI là đối tượng nghiên cứu ở RQ2, RQ3 và RQ4 | Chỉ **RQ2 và RQ4**; RQ3 không đi qua agent |
| Slide 23 và các câu tương ứng | Mỗi phiên có hai lệnh vi phạm | Dev1 và Dev3 hai, Dev2 và Dev4 một, **tổng sáu** — sửa cả ở báo cáo, bài báo, `Code/README.md`, `USAGE.md`, `Experiments/` |
| Slide 24 (biểu đồ) | Số lần thử lại mỗi phiên | **Lệnh pha retry mỗi phiên**; ghi chú slide 24 cũng sửa 7/9 → 6/9 |
| Báo cáo Mục 4.2 và 5.2.1; bài báo | 25 lệnh con git chỉ đọc | **26**, đếm lại từ mã sau khi gỡ `ls-remote` và `symbolic-ref`; ràng buộc bằng `test_git_read_only_subcommand_count_matches_report` |
| Báo cáo Mục 5.2.1 | 15 ca chặn nhầm liệt kê thành 5 + 4 + 3 + 2 | Bổ sung ca `find` nối ống sang `xargs grep` cho đủ 15 |
| Báo cáo Mục 5.2.1 | 14 ca lớp post lọt tiền kiểm | **13 trong 14**; một ca vẫn bị tiền kiểm chặn |
| Bìa báo cáo | HÀ NỘI, 11/2026 | **12/2026** |
| Mọi tài liệu | 19 phép kiểm hợp đồng | **24** (thêm 5 phép kiểm cho các đường lách ở việc 2 và 3) |

### D.3 Giải trình và bổ sung chứng cứ

| Nhận xét | Nội dung đã xử lý | Trạng thái |
|---|---|---|
| Phiên 04/12: báo cáo nói trình tự lệnh được ghi lại rồi chuẩn hóa, hồ sơ doanh nghiệp nói là chuỗi lệnh nhóm soạn sẵn | Nhóm **không** nộp được bản ghi của buổi đó. Mọi tài liệu (Mục 3.1, Mục 5.4, bài báo, `AI_USAGE.md`) nay mô tả RQ3 là **chuỗi lệnh do nhóm soạn**, không có kỹ sư nào trực tiếp gõ | Đã xử lý |
| Nhãn người thứ hai của bộ 182 ca | **Đã hoàn thành** (23/12/2026): 182/182 dòng `label_b` đã điền, Cohen's κ = 0,368, 60 ca bất đồng chốt `label_final` (**60/60 chốt theo người A** — xem ghi chú ở D.3). `label_a` là Võ Việt Hoàng, người B là Vũ Tiến Dũng — khớp `CONTRIBUTIONS.md`, `README.md` của benchmark và `AI_USAGE.md` | Đã xử lý |
| Phân công: Chương 5, Mục 3.3–3.4, 4.5–4.6, Phụ lục A, B khai cho hai người; Mục 4.7–4.8 chưa có người | Bảng ở Phụ lục B và `CONTRIBUTIONS.md` tách lại theo ranh giới mục, mỗi mục đúng một người chịu trách nhiệm chính; 4.7 giao Cao Đức Anh (TO-BE), 4.8 giao nhóm trưởng (quản lý kho mã) | Đã xử lý — **chờ từng thành viên tự xác nhận dòng của mình** |
| Dữ liệu gốc của RQ2 và RQ4 đã mất | Câu này nay đứng ngay cạnh 19/30 → 0/30 ở **tóm tắt** và **kết luận** của báo cáo, và ở **abstract** cùng mục kết quả RQ4 của bài báo | Đã xử lý |
| Tệp thông báo hoàn thành chứa số điện thoại và email | Kho mã đang **công khai** (API GitHub trả 200 khi không đăng nhập), nên hai mục này đã gỡ khỏi `THONG_BAO_HOAN_THANH.md` và chuyển sang gửi kèm trong thư nộp bài. *Lưu ý: chúng vẫn còn trong lịch sử Git đã đẩy lên* | Đã xử lý (trong tệp) |

### D.4 Việc nên làm trước buổi bảo vệ

- ~~Hoàn tất nhãn thứ hai cho bộ 182 ca rồi chạy `kappa.py`~~ — **đã xong**: Vũ Tiến Dũng điền 182/182 dòng `label_b`; `kappa.py` cho Cohen's κ = **0,368** (đồng thuận thô 122/182), 60 ca bất đồng đã chốt `label_final` trong `labels_adjudicated.csv`; `run_benchmark.py` dùng `label_final` cho FPR 19,0% / DR 87,4% (không đổi). **Nói thẳng để khỏi bị hỏi vặn:** cả **60/60** ca bất đồng đều chốt theo nhãn người A, nên `label_final` trùng `label_a` ở cả 182 dòng — đó là lý do các con số không đổi, không phải vì hai bộ nhãn trùng nhau. κ = 0,368 vẫn là kết quả thật về độ khó thống nhất của bộ tiêu chí; muốn FPR/DR độc lập với người A thì cần người thứ ba phân xử — ghi ở phần hạn chế, Mục 5.2.1 báo cáo.
- Phỏng vấn 2–3 người của team về quy trình AS-IS, xin xác nhận sơ đồ ở Mục 3.4. *(Bỏ qua theo quyết định của nhóm — việc 5 ở tệp việc.)*
- ~~Chuẩn bị trình diễn trực tiếp hai ca~~ — **đã xong**: script [`Code/scripts/demo_bao_ve.py`](Code/scripts/demo_bao_ve.py) in ra cả hai ca (chặn cờ `git` nguy hiểm, và hoàn tác giữ phần việc chưa commit), chạy được trên Windows, không cần Docker.
- Cách ghi học hàm giảng viên: **đã xác nhận ngày 23/12/2026 là `PGS. TS. Huỳnh Quyết Thắng`** — đúng với cả 8 chỗ đang ghi trong kho mã, không phải sửa. Tên tag bản cuối: `IT5440-FINAL-20261223`, đã đẩy lên `origin` và dời theo commit cuối.

## Tóm tắt trạng thái

| Trạng thái | Số mục | Ghi chú |
|---|---|---|
| Đã xử lý | 33 | Nêu ở các mục A.1--A.3, B và C; cộng mục "nhãn người thứ hai + κ" và mục "phát lại RQ3 trên bản công khai" nay đã xong |
| Xử lý một phần | 2 | Mô hình nền của RQ2; nhật ký truy vấn tài liệu |
| **Chưa xử lý** | **5** | Đều cần tài nguyên nhóm không có trước hạn nộp: môi trường Docker + Codex CLI trên POSIX (2 mục), người của doanh nghiệp (3) |

Riêng nhận xét lần 3 (Phần D), tính đến 24/12/2026:

| Trạng thái | Số mục | Ghi chú |
|---|---|---|
| Đã xử lý | 27 | Ba bản vá mã nguồn (việc 2, 3, 4); việc 1 (bảng mã thoát trên bản phát lại công khai); việc 4 (nhãn thứ hai + κ = 0,368); việc 5 (phát lại RQ3 công khai); việc 6 (script trình diễn); toàn bộ 15 chỗ câu chữ ở D.2 và 5 mục giải trình ở D.3 |
| Xử lý một phần | 0 | — |
| **Chưa xử lý** | **2** | Phỏng vấn AS-IS (nhóm chọn bỏ qua) và xác nhận của doanh nghiệp (việc của nhóm trưởng) |

Các mục chưa xử lý được liệt kê đầy đủ, không mục nào bị bỏ qua trong báo cáo:
mỗi mục đều có một câu trong báo cáo nêu rõ giới hạn tương ứng (Mục 5.2.1, Mục 5.4.2,
Mục 5.7 *Các mối đe dọa đến tính giá trị*, và Mục 6.3 *Hạn chế*).
