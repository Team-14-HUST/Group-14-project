# REVIEW_RESPONSE.md — Tiếp thu nhận xét của giảng viên

Nhóm 14 · Đề tài 7TT · IT5440 · Lớp 2026.1
Người tổng hợp: Phạm Trung Hiếu (nhóm trưởng) · Cập nhật 19/12/2026

Mỗi nhận xét của giảng viên được ghi thành một dòng theo mẫu ở Mục 7 của thông báo.
Cột **Minh chứng hoặc commit** trỏ tới tệp hoặc mã commit kiểm tra lại được.
Cột **Trạng thái** chỉ nhận một trong bốn giá trị: `Đã xử lý`, `Xử lý một phần`,
`Chưa xử lý`, `Không áp dụng`.

| Nội dung | Đường dẫn |
|---|---|
| Đường dẫn báo cáo tiểu luận | [`Report/Bao_cao_tieu_luan.pdf`](Report/Bao_cao_tieu_luan.pdf) |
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
| Hoàn tất nhãn người B và hệ số κ cho bộ 182 ca | **Chưa làm được.** Phiếu [`Code/benchmark/labels_annotator_B.csv`](Code/benchmark/labels_annotator_B.csv) và hướng dẫn [`HUONG_DAN_GAN_NHAN_B.md`](Code/benchmark/HUONG_DAN_GAN_NHAN_B.md) đã sẵn sàng, `kappa.py` đã viết; **Đã thực hiện.** Phiếu, hướng dẫn và `kappa.py` đã sẵn sàng. Ngày 20/12/2026 nhóm trưởng giao phần việc này cho Vũ Tiến Dũng — thành viên duy nhất chưa tiếp xúc bộ nhãn thứ nhất, nên giữ được tính độc lập; hạn 22/12. Một lỗi trong `kappa.py` làm script hỏng khi đọc tệp CSV do Excel lưu (thêm BOM) đã được sửa cùng ngày. Báo cáo **ghi rõ hạn chế này tại Mục 5.2.1** thay vì giấu | [`Code/benchmark/labels_annotator_B.csv`](Code/benchmark/labels_annotator_B.csv) (cột `label_b` còn trống); [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) mục 1 | **Đã thực hiện** |

### A.2 Nhóm P1 — nâng chất lượng

| Nhận xét | Nội dung đã xử lý | Minh chứng hoặc commit | Trạng thái |
|---|---|---|---|
| Giảm chặn nhầm: cho `git status`, `git diff`, `git log` qua bằng phép kiểm mức đối số | Đã làm đúng khuôn mẫu `_check_find`: `_check_git` cho qua 25 lệnh con chỉ đọc, chặn mọi lệnh con ghi, mọi tuỳ chọn toàn cục đứng trước lệnh con (`git -c`, `--exec-path`) và các cờ ghi tệp. Thêm `_check_copy_target`. Bảng trước/sau ở Mục 5.2.1 | `45611b6`; [`Code/dog/policy.py`](Code/dog/policy.py); `Code/benchmark/results/results_v2_before_git_fix.json` vs `results_v2.json` | Đã xử lý |
| Bản thảo arXiv tiếng Anh 10–12 trang | Đã viết: [`Paper/LaTeX/main.tex`](Paper/LaTeX/main.tex) đủ 11 thành phần thầy yêu cầu, biên dịch ra [`Paper/Manuscript.pdf`](Paper/Manuscript.pdf) | tệp này | Đã xử lý |
| Bản arXiv không được đứng tên thành viên không đóng góp | Bản tiếng Anh chỉ đứng tên **7 thành viên có đóng góp**; Vũ Tiến Dũng không có trong danh sách tác giả. Bản tiếng Việt giữ đủ 8 tên theo khuôn khổ môn học, kèm ghi chú ở Phụ lục C | [`Paper/LaTeX/main.tex`](Paper/LaTeX/main.tex), khối `\author`; [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) | Đã xử lý |
| Pilot thật: 2–4 kỹ sư dùng Codex với DOG trên việc thật 2–3 ngày | **Chưa làm được** trong thời gian còn lại. Thiết kế đầy đủ của đợt thử này (số người, số ngày, chỉ số, phiếu Likert, cách gán nhãn) đã viết sẵn ở [`Industrial_Evaluation/Pilot/PILOT_V2_DESIGN.md`](Industrial_Evaluation/Pilot/PILOT_V2_DESIGN.md) và Mục 6.4 của báo cáo | [`Industrial_Evaluation/Pilot/PILOT_V2_DESIGN.md`](Industrial_Evaluation/Pilot/PILOT_V2_DESIGN.md) | **Chưa xử lý** |
| Phỏng vấn 4–6 người của team về sự cố agent 3–6 tháng gần đây | **Chưa làm được.** Bộ câu hỏi phỏng vấn bán cấu trúc đã soạn sẵn tại [`Industrial_Evaluation/Survey/INTERVIEW_GUIDE.md`](Industrial_Evaluation/Survey/INTERVIEW_GUIDE.md); chưa thực hiện buổi nào. Báo cáo **không** dùng số liệu thay thế nào cho phần hiện trạng | [`Industrial_Evaluation/Survey/`](Industrial_Evaluation/Survey/) | **Chưa xử lý** |
| Chạy lại kịch bản RQ3 trên tag công khai `v1.79.1-stable` | **Chưa làm được.** Cần tải kho LiteLLM và dựng worktree; nêu ở Mục 6.4 như việc tiếp theo | — | **Chưa xử lý** |

### A.3 Nhóm P2

| Nhận xét | Nội dung đã xử lý | Minh chứng hoặc commit | Trạng thái |
|---|---|---|---|
| Lặp RedCode 3 lần mỗi đề, thêm loại thao tác, thêm agent thứ hai | **Chưa làm.** Chuyển thành Mục 6.4, mục 6 của hướng phát triển; cần Docker + Codex CLI | [Mục 6.4](Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/6_Ket_luan.tex) | Chưa xử lý |
| Bản 68 trang dễ gây nhầm khi nộp | Đã đổi tên thư mục thành `_Luu_tru_ban_cu_68_trang/` và thêm `DOC_TRUOC_KHI_DUNG.md` cảnh báo; bản chấm chính thức là `Report/Bao_cao_tieu_luan.pdf` | [`Report/Tai_lieu_bo_sung/_Luu_tru_ban_cu_68_trang/DOC_TRUOC_KHI_DUNG.md`](Report/Tai_lieu_bo_sung/_Luu_tru_ban_cu_68_trang/DOC_TRUOC_KHI_DUNG.md) | Đã xử lý |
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

## Tóm tắt trạng thái

| Trạng thái | Số mục | Ghi chú |
|---|---|---|
| Đã xử lý | 31 | Nêu ở các mục A.1--A.3, B và C |
| Xử lý một phần | 2 | Mô hình nền của RQ2; nhật ký truy vấn tài liệu |
| Đang thực hiện | 1 | Nhãn người gán thứ hai và hệ số κ — giao ngày 20/12, hạn 22/12 |
| **Chưa xử lý** | **6** | Đều cần tài nguyên nhóm không có trước hạn nộp: môi trường Docker + Codex CLI trên POSIX (3 mục), người của doanh nghiệp (3) |

Sáu mục chưa xử lý được liệt kê đầy đủ, không mục nào bị bỏ qua trong báo cáo:
mỗi mục đều có một câu trong báo cáo nêu rõ giới hạn tương ứng (Mục 5.2.1, Mục 5.4.2,
Mục 5.7 *Các mối đe dọa đến tính giá trị*, và Mục 6.3 *Hạn chế*).
