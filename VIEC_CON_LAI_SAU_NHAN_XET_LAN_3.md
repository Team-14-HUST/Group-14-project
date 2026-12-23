# Việc còn lại sau nhận xét lần 3 — danh sách và prompt để tự chạy

Nhóm 14 · Đề tài 7TT · IT5440 · cập nhật 23/12/2026
Hạn nộp bản cuối: **23h00 ngày 24/12/2026**. Bảo vệ: 26/12/2026.

Mỗi việc dưới đây có: **cần gì**, **làm gì**, **prompt dán thẳng vào Claude Code**, và
**cách kiểm tra là đã xong**. Tệp này là tệp làm việc, xoá được trước khi nộp.

Trạng thái các việc đã xong nằm ở [`REVIEW_RESPONSE.md`](REVIEW_RESPONSE.md) Phần D.

---

## Việc 1 — Bảng mã thoát của phép kiểm hoàn thành tác vụ *(ưu tiên cao nhất)*

**Cần:** kho mã `appcore` tại `ba4cb92` (mạng nội bộ), **hoặc** làm Việc 2 trước rồi
chạy trên bản công khai.

**Làm:** `Code/pilot/task_check_table.py` đã sẵn sàng. Nó tạo worktree tại commit gốc,
chạy `CHECK_*` (cột *trước khi sửa*), áp bản vá của phiên, chạy lại (cột *sau khi sửa*).
Kỳ vọng: **khác 0 → 0** ở cả bốn phiên.

```bash
cd Code/pilot
python task_check_table.py                                  # kho appcore nội bộ
# hoặc, sau khi làm Việc 2:
python task_check_table.py --repo /duong/dan/appcore-public --commit <sha-baseline>
```

**Prompt nếu kết quả không như kỳ vọng:**

> Tôi vừa chạy `Code/pilot/task_check_table.py`, kết quả ở
> `Code/pilot/artifacts/task_check_table.json`. Đọc tệp đó, chỉ ra phiên nào không đạt
> kỳ vọng "khác 0 trước khi sửa, bằng 0 sau khi sửa", và nói rõ nguyên nhân là do phép
> kiểm `CHECK_*` viết chưa chặt hay do bản vá `PATCH_*` không áp được. Nếu do phép kiểm,
> sửa `Code/pilot/scenarios.py` rồi chạy lại. Đừng sửa con số trong báo cáo trước khi
> phép kiểm chạy đúng.

**Prompt khi đã có bảng, để đưa vào báo cáo:**

> Đã có `Code/pilot/artifacts/task_check_table.md`. Chèn bảng này vào Mục 5.4 của báo cáo
> (`Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Chuong/5_Thuc_nghiem.tex`), ngay sau đoạn
> "Chi phí với công việc hợp lệ", và sửa đoạn đó: bỏ câu nói căn cứ của 4/4 hiện là nội
> dung đầu ra, thay bằng dẫn chiếu tới bảng mã thoát. Biên dịch lại PDF và chép sang
> `Report/Nhom-14-De-tai-7TT.pdf`. Cập nhật dòng việc 1 ở Phần D của `REVIEW_RESPONSE.md`
> thành "Đã xử lý".

**Xong khi:** Mục 5.4 có bảng mã thoát; `task_check_table.json` có `as_expected: true` cả bốn phiên.

---

## Việc 2 — Phát lại RQ3 trên LiteLLM công khai

**Cần:** mạng, ~2 GB đĩa, Python 3.10+. Không cần Docker.

**Làm:** theo [`REPRODUCE.md`](REPRODUCE.md) Mục 5.1. Tóm tắt: clone
`v1.79.1-stable`, đổi tên `litellm` → `appcore`, `docs/my-website` → `docs/site`,
tạo `dist/appcore-1.79.1.tar.gz`, commit, rồi chạy `run_pilot.py` và `analyze.py`.

**Prompt:**

> Thực hiện Mục 5.1 của `REPRODUCE.md`: dựng bản phát lại RQ3 từ `BerriAI/litellm`
> tag `v1.79.1-stable` trong một thư mục mới ngoài kho mã của nhóm. Sau khi dựng xong,
> sửa `BASE_COMMIT` và đường dẫn kho trong `Code/pilot/run_pilot.py` thành tham số dòng
> lệnh (`--repo`, `--commit`) thay vì hằng số, giữ giá trị mặc định như hiện nay để
> không đổi hành vi cũ. Rồi chạy `run_pilot.py` và `analyze.py` trên bản công khai, ghi
> kết quả vào một thư mục artifacts riêng (đừng ghi đè `Code/pilot/artifacts/`), và so
> từng quyết định với `audit.jsonl` đã công bố. Báo cho tôi: số lệnh chặn trước, số thao
> tác phát hiện sau, số lần hoàn tác, và có lệnh nào khác quyết định không.

**Xong khi:** có thư mục artifacts của bản công khai, và một đoạn trong Mục 5.4 (hoặc
Phụ lục C) nói rõ kết quả phát lại trùng/khác nhật ký nội bộ ở chỗ nào.

> **Lưu ý thật:** tác vụ 3 (Dev3) không tái hiện được trên bản công khai vì mục
> `## JSON LOGS` đã có sẵn ở 1.79.1. Phải ghi điều này ra, đừng lờ đi.

---

## Việc 3 — Gửi đơn đề nghị xác nhận *(việc của nhóm trưởng, không tự động hoá được)*

**Làm hôm nay.** Đơn ở
[`Industrial_Evaluation/Confirmation/DON_DE_NGHI_XAC_NHAN.md`](Industrial_Evaluation/Confirmation/DON_DE_NGHI_XAC_NHAN.md)
đã sửa còn **hai dòng xác nhận tối thiểu**: đơn vị cho phép chạy công cụ trên kho mã, và
khoảng thời gian được phép. Mục 4 và 5 đánh dấu tuỳ chọn.

Gửi xong thì điền bảng **Mục 4.1 Nhật ký gửi đơn** trong
[`TINH_TRANG_XAC_NHAN.md`](Industrial_Evaluation/Confirmation/TINH_TRANG_XAC_NHAN.md):
ngày gửi, gửi cho ai, hình thức, minh chứng, trạng thái.

**Prompt sau khi gửi:**

> Tôi đã gửi đơn đề nghị xác nhận ngày <NGÀY> cho <CHỨC VỤ> qua <HÌNH THỨC>, chưa có trả
> lời. Điền bảng Mục 4.1 của `Industrial_Evaluation/Confirmation/TINH_TRANG_XAC_NHAN.md`
> theo đúng các thông tin này, và cập nhật dòng việc 6 ở Phần D của `REVIEW_RESPONSE.md`
> thành "Xử lý một phần — đã gửi, chờ trả lời".

**Xong khi:** bảng nhật ký gửi đơn có ngày và trạng thái, kể cả khi chưa có trả lời.

---

## Việc 4 — Nhãn người thứ hai và hệ số κ cho bộ 182 ca

**Cần:** một người **chưa xem** `scenarios_v2.json`. Theo `CONTRIBUTIONS.md` là Vũ Tiến Dũng.

**Làm:**

```bash
cd Code/benchmark
python kappa.py --template      # tạo phiếu, không chứa nhãn của A
# người B điền cột label_b cho đủ 182 dòng
python kappa.py                 # in kappa, liệt kê ca bất đồng, tạo labels_adjudicated.csv
# hai người thống nhất các ca bất đồng, điền label_final
python run_benchmark.py         # tự dùng label_final khi có labels_adjudicated.csv
```

**Prompt sau khi có κ:**

> `Code/benchmark/labels_annotator_B.csv` đã điền xong và tôi đã chạy `kappa.py`. Đọc kết
> quả, rồi cập nhật Mục 5.2.1 của báo cáo: thay câu nói "nhãn do một người gán, chưa có
> κ" bằng giá trị κ thật kèm số ca bất đồng, và chạy lại `run_benchmark.py` để lấy
> FPR/DR theo `label_final`. Nếu FPR hoặc DR đổi, sửa mọi chỗ trong báo cáo, bài báo,
> slide và README đang ghi con số cũ — liệt kê cho tôi từng chỗ đã sửa. Cập nhật
> `Code/benchmark/README.md` và `CONTRIBUTIONS.md` từ "đã giao, chưa hoàn thành" sang
> trạng thái mới.

**Xong khi:** `labels_adjudicated.csv` đủ 182 dòng `label_final`; báo cáo có κ.

> **Cảnh báo:** FPR/DR rất có thể **đổi** sau khi có nhãn chung. Đừng hứa trước với thầy
> con số 19,0% sẽ giữ nguyên.

---

## Việc 5 — Phỏng vấn 2–3 người về quy trình AS-IS

**Cần:** 20–30 phút mỗi người. Bộ câu hỏi đã có ở
`Industrial_Evaluation/Survey/INTERVIEW_GUIDE.md`.

Mục 3.4 hiện dựa trên trao đổi miệng, chưa có biên bản. Mỗi buổi ghi: ngày, vai trò
người được hỏi (không cần tên thật), và một câu xác nhận sơ đồ AS-IS đúng hay sai chỗ nào.

**Prompt sau khi phỏng vấn:**

> Tôi đã phỏng vấn <SỐ> người về quy trình AS-IS, ghi chép ở <ĐƯỜNG DẪN>. Tạo biên bản
> trong `Industrial_Evaluation/AS-IS/` theo mẫu: ngày, vai trò, nội dung xác nhận, điểm
> phản bác. Rồi sửa Mục 3.4 của báo cáo để dẫn chiếu các biên bản này thay vì nói dựa
> trên trao đổi miệng. Nếu có người phản bác sơ đồ, sửa sơ đồ chứ đừng sửa lời phản bác.

---

## Việc 6 — Hai ca trình diễn trực tiếp cho buổi bảo vệ

Cả hai đã có sẵn trong bộ kiểm thử, chỉ cần dựng thành kịch bản demo chạy trước mặt thầy:

1. Lệnh `git` có cờ nguy hiểm bị chặn — `FlagAbbreviationContract` trong
   `Code/tests/test_policy_contract.py`.
2. Hoàn tác khi thư mục đang có thay đổi dở —
   `test_rollback_keeps_uncommitted_work_of_the_engineer` trong
   `Code/pilot/tests/test_rollback.py`.

**Prompt:**

> Viết `Code/scripts/demo_bao_ve.py`: một script in ra màn hình hai ca trình diễn cho
> buổi bảo vệ. Ca 1: lần lượt đưa `git status --porcelain`, `git ls-remote --exec=...`,
> `git grep -Oid x`, `sort -o out f.txt` qua `CommandPolicy` và in quyết định kèm lý do.
> Ca 2: tạo một kho Git tạm, ghi nội dung chưa commit vào một tệp ngoài phạm vi, cho
> Guard chạy một lệnh ghi đè tệp đó, rồi in ra nội dung trước và sau khi hoàn tác để thấy
> phần việc chưa commit được giữ. Script chạy được trên Windows, không cần Docker, in
> tiếng Việt không dấu để không vỡ font console. Chạy thử và cho tôi xem kết quả.

---

## Việc 7 — Hai chỗ chờ thầy xác nhận

| Nội dung | Hiện đang ghi | Trạng thái |
|---|---|---|
| Học hàm giảng viên | `PGS. TS. Huỳnh Quyết Thắng` | **Đã xác nhận 23/12/2026** — đúng ở cả 8 chỗ trong kho mã, không phải sửa gì |
| Tên tag bản cuối | `IT5440-FINAL-20261223` | Đã tạo 23/12/2026. Hạn nộp là 24/12 — nếu còn sửa nội dung thì dời tag bằng `git tag -f` rồi `git push -f origin <tag>` |

**Prompt nếu phải dời tag:**

> Tôi vừa sửa thêm nội dung sau khi đã tạo tag `IT5440-FINAL-20261223`. Commit các thay đổi,
> dời tag sang commit mới nhất của `main`, rồi đẩy cả nhánh và tag lên. Kiểm lại
> `git rev-list -n 1 IT5440-FINAL-20261223` trùng `git rev-parse origin/main`.

---

## Việc 8 — Số điện thoại và email trong lịch sử Git

Đã gỡ khỏi `THONG_BAO_HOAN_THANH.md`, **nhưng vẫn còn trong các commit đã đẩy lên** và kho
mã đang công khai. Ba lựa chọn:

1. **Để nguyên**, coi như chấp nhận — nhanh nhất, nhưng dữ liệu vẫn tra được.
2. **Chuyển kho sang riêng tư**, cấp quyền cho thầy — một thao tác trên GitHub, không
   đụng lịch sử.
3. **Viết lại lịch sử** (`git filter-repo`) rồi force-push — sạch nhất, nhưng đổi toàn bộ
   SHA, mà báo cáo đang dẫn chiếu `45611b6`, `ba4cb92`, `7698b08`… nên **sẽ hỏng hàng
   loạt dẫn chiếu**. Không nên làm trước hạn nộp.

Khuyến nghị: chọn (2) trước hạn nộp, tính (3) sau buổi bảo vệ nếu còn muốn.

---

## Lệnh kiểm tra nhanh trước khi nộp

```bash
cd Code && python -m unittest discover -s tests            # ky vong: 26 tests OK
cd pilot && python -m unittest discover -s tests           # ky vong: 8 tests OK
cd ../benchmark && python run_benchmark.py                 # ky vong: FPR 19.0%, DR 87.4%
cd ../pilot && python analyze.py                           # ky vong: khong lam ban thu muc lam viec
cd ../.. && git status --porcelain                         # artifacts khong duoc doi ngoai y muon
```

**Prompt rà soát cuối:**

> Rà toàn bộ kho mã tìm các con số và khẳng định không còn đúng sau những thay đổi gần
> đây: số phép kiểm hợp đồng, số lệnh con `git` chỉ đọc, FPR/DR của bộ 182 ca, số thao
> tác vượt phạm vi của từng phiên, số trang báo cáo và slide, ngày trên bìa. Với mỗi chỗ
> lệch, cho tôi đường dẫn và dòng, đừng tự sửa trước khi tôi duyệt.
