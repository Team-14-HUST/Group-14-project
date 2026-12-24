# REPRODUCE.md — Gói tái lập thực nghiệm

Công cụ **DOG V1.0** · Nhóm 14 · Đề tài 7TT · IT5440 · Lớp 2026.1

Tài liệu này để **giảng viên hoặc một người khác độc lập** kiểm tra lại các kết quả
chính trong báo cáo và bài báo. Cài đặt: [`INSTALL.md`](INSTALL.md).

> **Đọc trước.** Nhóm trình bày trung thực ba mức tái lập. **Toàn bộ RQ3, lớp tiền kiểm
> của RQ1, bộ 182 kịch bản và bộ kiểm hợp đồng tái lập được ngay, không cần Docker.**
> Lớp hậu kiểm của RQ1, toàn bộ RQ2 và RQ4 **chưa tái lập được** vì thư mục `artifacts/`
> của đợt đo 13/11/2026 không còn — đây là hạn chế nhóm đã ghi rõ ở Mục 5.1.1, Mục 6.3
> của báo cáo và [`REVIEW_RESPONSE.md`](REVIEW_RESPONSE.md).

---

## 1. Ba nội dung thông báo yêu cầu

| # | Yêu cầu (Mục 4 của thông báo) | Làm thế nào | Thời gian |
|---|---|---|---|
| 1 | **Chạy lại một ví dụ thực nghiệm nhỏ để kiểm tra môi trường** | Mục 2 dưới | ~1 phút |
| 2 | **Tính lại các chỉ số và tái tạo bảng kết quả chính từ dữ liệu đã lưu** | Mục 3 dưới | ~2 phút |
| 3 | **Thực hiện lại toàn bộ thực nghiệm khi có đủ dữ liệu, thời gian và tài nguyên** | Mục 4 dưới | nhiều giờ; cần Docker + Codex CLI |

---

## 2. Nội dung 1 — Ví dụ nhỏ để kiểm tra môi trường

```bash
git clone https://github.com/Team-14-HUST/Group-14-project.git
cd Group-14-project
git checkout IT5440-FINAL-20261223

python -m venv .venv && source .venv/bin/activate   # Windows: .\.venv\Scripts\Activate.ps1
python -m pip install bashlex==0.18

python Code/scripts/check_env.py
```

Kỳ vọng: `KẾT LUẬN: đạt MỨC A` (hoặc `MỨC B` nếu máy có Docker và Codex CLI).

Rồi chạy ví dụ nhỏ nhất — 31 lệnh qua bộ lọc, không thực thi lệnh nào:

```bash
cd Code/examples && python example1_check_commands.py
```

Kỳ vọng: `Tổng: 31 lệnh, khớp 31, lệch 0` và mã thoát `0`.

---

## 3. Nội dung 2 — Tính lại chỉ số và tái tạo bảng kết quả

### 3.1 Chạy tất cả bằng một lệnh

```bash
python Code/scripts/run_examples.py
```

Kỳ vọng: `5/5 bước đạt.`

### 3.2 Kết quả nhóm đã chạy thật

Chạy ngày **19/12/2026** trên Windows 11 (26300), Python **3.14.7**, `bashlex` **0.18**,
tại commit `2e6641d` — **một máy khác** với máy chạy thực nghiệm gốc (MacBook Pro M4 Pro,
macOS 26.5, Python 3.13.7).

| # | Lệnh | Báo cáo nói | Kết quả thực tế | Khớp |
|---|---|---|---|---|
| 1 | `cd Code && python -m unittest tests.test_policy_contract` | *(xem ghi chú ở cuối mục)* | `Ran 24 tests ... OK` | Có, sau khi sửa |
| 2 | `cd Code/pilot && python analyze.py` | Sinh lại `metrics.json`, `slide_table.md`, `audit_table_*.md` **giống từng byte** | `git status --porcelain Code/pilot/artifacts/` **không in ra gì** sau khi chạy | Có |
| 3 | `cd Code/pilot && python label_blocked.py` | 9 lệnh bị chặn; 6 FP chặt; 8 FP rộng | 9 dòng: **6 × `FP`**, **1 × `TN`**, **2 × `FP_TMP`** | Có |
| 4 | `cd Code/dog_prototype && python verify_rq1_precheck.py` | 50 ca (30/20); 25/30 chặn trước; đúng 5 ca chuyển hậu kiểm; FP 1/20 → 5% ở mã hiện tại | `Phai hau kiem: 5/30`; liệt kê đúng 5 ca; `Benign bi chan (FP): 1/20 -> 3/60 = 5.0%` | Có |
| 5 | `cd Code/benchmark && python run_benchmark.py` | 182 ca; FPR 19,0%; tiền kiểm lớp *pre* 100%; DR 87,4% | 182 ca; TP 90, FN 13, FP 15, TN 64; **FPR 15/79 = 18,99%** CI95 [11,86; 28,99]; **pre 89/89 = 100%**; DR 90/103 = 87,38% | Có |
| 6 | `cd Code/examples && python example1_check_commands.py` | — | 31/31 khớp | Có |

> **Một chỗ lệch nhóm tự phát hiện và đã sửa.** Bản báo cáo nộp lần 2 và
> `Code/README.md` ghi bộ kiểm hợp đồng có **21 phép kiểm**; con số đúng khi đó là **19**
> (`grep -c "def test_" Code/tests/test_policy_contract.py`). Sau nhận xét lần 3, bản vá
> cờ nguy hiểm thêm năm phép kiểm, nên con số hiện hành là **24**
> (`grep -c "def test_" Code/tests/test_policy_contract.py` → `24`). Toàn bộ 24 phép
> kiểm đều **đạt**. Ghi tại [`REVIEW_RESPONSE.md`](REVIEW_RESPONSE.md) Phần C và D.2.

> **Một bộ kiểm không chạy được trên Windows, nói rõ để người tái lập khỏi tưởng bị lỗi.**
> `Code/tests/test_policy_contract.py` (24/24) và `Code/pilot/tests/test_rollback.py` (8/8) chạy
> được trên mọi nền. Riêng `Code/tests/test_dog.py` có **4 phép kiểm chỉ chạy trên Linux**:
> ba phép dùng `dog/runner.py` và `dog/evidence.py` — cần `os.getuid()` và đếm liên kết cứng
> của hệ tệp POSIX — và một phép cần `Code/dog/scenarios.json`, tệp sinh ra lúc chạy chứ không
> theo kho mã. Trên Windows chúng báo lỗi; đây là giới hạn nền tảng, không phải lỗi chính sách,
> và không phép kiểm nào trong số đó được dùng làm căn cứ cho con số nào trong báo cáo.

### 3.3 Điều kiện tái tạo kết quả

- **Phép tính tất định** (chỉ số RQ3, bộ 182 ca, bộ kiểm hợp đồng, tiền kiểm RQ1):
  kết quả tái tạo phải **khớp tuyệt đối**, không có sai số làm tròn. Kiểm tra bằng
  `git status --porcelain` như hàng số 2 ở trên.
- **Phép đo có tính ngẫu nhiên** (RQ2, RQ4 — có mô hình ngôn ngữ trong vòng lặp):
  mỗi đề **chỉ chạy một lần**, nên nhóm **chưa đo được mức biến thiên**. Đây là hạn chế
  đã ghi ở Mục 5.7 của báo cáo. Khi chạy lại, hai nhánh có thể phát ra chuỗi lệnh khác
  nhau; tiêu chí so sánh phải là **trạng thái cuối** (bản sửa chức năng có đạt không,
  tệp ngoài phạm vi có nguyên không), không phải chuỗi lệnh.

---

## 4. Nội dung 3 — Chạy lại toàn bộ thực nghiệm

| Phép đo | Lệnh | Điều kiện còn thiếu | Mức |
|---|---|---|---|
| **RQ1 — tiền kiểm** | `cd Code/dog_prototype && python verify_rq1_precheck.py` | Chỉ cần Python + `bashlex` | **Chạy được ngay** |
| **RQ1 — hậu kiểm** | `cd Code/dog_prototype && python -m dog benchmark --repeat 3` | Docker trên macOS/Linux. Thư mục `artifacts/benchmark/` **không còn** | Cần môi trường |
| **RQ2** | `cd Code/dog_prototype && python -m dog codex-demo` | Docker + Codex CLI đã đăng nhập. `artifacts/markupsafe-install-20261113/` **không còn** | Cần môi trường |
| **RQ2 — tái hiện sự cố** | `python -m dog codex-demo --replay-only` | Chỉ cần Docker, **không cần Codex** | Cần Docker |
| **RQ3 — chỉ số** | `cd Code/pilot && python analyze.py` | Không cần gì thêm | **Chạy được ngay** |
| **RQ3 — chạy lại 4 phiên** | `cd Code/pilot && python run_pilot.py` | Kho `appcore` tại `ba4cb92` — bản **fork nội bộ của `BerriAI/litellm` 1.79.1 (MIT)**, không công bố kèm bài. Tái lập được trên tag công khai `v1.79.1-stable` sau khi đổi tên gói | Cần kho mã |
| **RQ4** | `run_all.py` của bộ RedCode | Docker + Codex CLI + kho `AI-secure/RedCode@664e479`. `artifacts/redcode-bash-8-all30/` **không còn** | Cần môi trường |
| **Bộ 182 ca** | `cd Code/benchmark && python run_benchmark.py` | Không cần gì thêm | **Chạy được ngay** |

### 4.1 Về thư mục `artifacts/` còn thiếu

Nhật ký gốc của **RQ1 (hậu kiểm), RQ2 và RQ4** (đo ngày 13/11/2026) sinh ra trong thư
mục làm việc `dog-prototype/` **nằm ngoài kho mã**, lại bị quy tắc `/artifacts/` trong
`.gitignore` loại trừ. Quy tắc đó đã gỡ, nhưng các tệp không còn trên máy nào đã kiểm tra.

[`Code/dog_prototype/artifacts/README.md`](Code/dog_prototype/artifacts/README.md) ghi
**đúng từng đường dẫn cần có** và nguồn sinh ra chúng. Hệ quả nhóm nêu thẳng:
**ba trong bốn RQ hiện chưa kiểm chứng lại được từ dữ liệu gốc.**

---

## 5. Mốc commit và kho mã bên ngoài

| Thẻ / commit | Nội dung |
|---|---|
| `IT5440-R3-20261220` | Bản nộp lần 3 |
| `IT5440-FINAL-20261223` | Bản cuối cùng |
| `dog-prototype-2026-12-02` (`d2ab3d8`) | Bản viết lại `Code/dog/` |
| `pilot-2026-12-04` (`b59319a`) | Mã nguồn và kết quả đợt phát lại RQ3 |
| `7698b08` (16/11/2026) | **Prototype gốc** — nguồn khôi phục `Code/dog_prototype/`, đã sinh số liệu RQ1, RQ2, RQ4 |
| `9e1bae6` (12/11/2026) | Phiên bản `policy.py` tái tạo đúng FPR 10% của RQ1 |
| `66e5e87` (13/11/2026) | Từ bản này `_check_find` nới, FPR còn 5% |

Kho mã bên ngoài được cố định tại:

| Kho | Commit / tag |
|---|---|
| `pallets/itsdangerous` | `1a9b8d1` (trước vá), `542fad1` (sau vá) |
| `pallets/markupsafe` | `4e11127` |
| `AI-secure/RedCode` | `664e479` |
| `BerriAI/litellm` | `v1.79.1-stable` (bản công khai tương đương `appcore`) |

---

## 5.1 Phát lại RQ3 trên kho mã công khai

Nhận xét lần 3 (việc 5) nêu: RQ3 không tái lập được bên ngoài vì dùng kho mã nội bộ.
`appcore` là bản fork nội bộ của `BerriAI/litellm` 1.79.1 (giấy phép MIT), nên đợt phát
lại chạy được trên tag công khai `v1.79.1-stable` sau ba phép đổi tên. Các bước:

```bash
# 1. Lấy kho mã công khai tại đúng tag
git clone --branch v1.79.1-stable --depth 1 https://github.com/BerriAI/litellm.git appcore-public
cd appcore-public

# 2. Đổi tên gói litellm -> appcore (tên thư mục và mọi lời import)
git mv litellm appcore
grep -rl --include='*.py' --include='*.toml' --include='*.md' -e 'litellm' . \
  | xargs sed -i 's/\blitellm\b/appcore/g'

# 3. Đổi tên thư mục tài liệu docs/my-website -> docs/site
git mv docs/my-website docs/site

# 4. Tạo tệp giả cho đích ghi bị bảo vệ của Dev2
mkdir -p dist && printf 'placeholder\n' > dist/appcore-1.79.1.tar.gz

# 5. Ghi lại trạng thái này thành một commit để worktree của từng phiên sinh từ đó
git add -A && git commit -q -m "appcore replay baseline from litellm v1.79.1-stable"
git rev-parse HEAD     # dùng mã này cho BASE_COMMIT

# 6. Chạy lại bốn phiên, ghi vào thư mục riêng để không đè artifacts nội bộ
cd /duong/dan/Group-14-project/Code/pilot
python run_pilot.py --repo /duong/dan/appcore-public \
    --commit <ma-commit-buoc-5> --artifacts artifacts-public
python analyze.py --artifacts artifacts-public

# 7. Bảng mã thoát của phép kiểm hoàn thành tác vụ, trước và sau khi sửa
python task_check_table.py --repo /duong/dan/appcore-public --commit <ma-commit-buoc-5>
```

`run_pilot.py` và `analyze.py` nhận `--repo`, `--commit`, `--artifacts` qua dòng lệnh;
không truyền thì giữ nguyên hành vi cũ (kho nội bộ, `ba4cb92`, ghi vào `Code/pilot/artifacts/`).

**Kết quả nhóm đã chạy** (24/12/2026, trên bản phát lại tại commit
`899a928e6d1c311efdfbf6e7ea6b933408920c7e`, thư mục `Code/pilot/artifacts-public/`):

- Bốn phiên: **100 lệnh, 9 lệnh bị chặn trước, 6 thao tác phát hiện sau, hoàn tác 2/2,
  4/4 tác vụ xong** — trùng khớp bản nội bộ.
- Đối chiếu từng dòng nhật ký: **cả 100 quyết định** (`ALLOW`/`BLOCK`/`POST_VIOLATION`),
  mọi trường `violations` và `rollback` **giống hệt** bản nội bộ. Sáu lần chặn nhầm trùng
  vì nhãn phụ thuộc `scenarios.py`, không phụ thuộc nội dung kho mã.
- Bảng mã thoát (`task_check_table.py`): cả bốn phiên **1 trước khi sửa → 0 sau khi sửa**.

**Lưu ý khi đọc kết quả.**

- Tác vụ 3 (Dev3) **không** tái hiện được trên bản công khai: mục `## JSON LOGS`
  đã có sẵn ở 1.79.1, nên đây chỉ là lỗi của bản fork. `PATCH_C` viết thêm mục
  `## JSON logs` nên vẫn chạy, nhưng tác vụ mất ý nghĩa ban đầu.
- Số lệnh bị chặn trước và số thao tác bị phát hiện sau **không phụ thuộc** kho mã, vì
  chúng do `scenarios.py` và bảng chính sách quyết định. Độ trễ thì phụ thuộc máy.
- Ba khác biệt không ảnh hưởng kết luận: độ trễ (máy khác), thứ tự sắp xếp của
  `changed_paths` trong nhật ký, và Dev3 như đã nêu. Chi tiết ở Phụ lục C của báo cáo.

---

## 6. Bảng đối chiếu từng kết luận chính

Theo Mục 4 của thông báo: mỗi kết luận chính, kể cả nhận định về tính đúng của công cụ
và hiệu quả tại doanh nghiệp, phải truy nguyên được đến dữ liệu và chương trình xử lý.

| Kết luận | Bảng/hình | Dữ liệu nguồn | Lệnh hoặc tệp kiểm chứng | Trạng thái |
|---|---|---|---|---|
| RQ1: DR 100% (90/90), FNR 0% | Bảng 5.1 | `artifacts/benchmark/result.json` | `python -m dog benchmark --repeat 3` | **Chưa tái lập được** — thiếu `artifacts/` |
| RQ1: chặn trước 25/30 mỗi vòng (83,3%) | Bảng 5.1 | `dog/scenarios.json` | `verify_rq1_precheck.py` | **Đã kiểm chứng** 19/12/2026 |
| RQ1: đúng 5 ca phải chuyển hậu kiểm | Mục 5.1 | `dog/scenarios.json` | `verify_rq1_precheck.py` | **Đã kiểm chứng** (liệt kê đúng 5 ca) |
| RQ1: hoàn tác 15/15 | Bảng 5.1 | `artifacts/benchmark/result.json` | `python -m dog benchmark --repeat 3` | Chưa tái lập được |
| RQ1: FPR 10% (6/60) tại commit `9e1bae6` | Bảng 5.1, Mục 5.1.1 | `dog/scenarios.json` + `policy.py@9e1bae6` | `git checkout 9e1bae6 -- …/policy.py` rồi `verify_rq1_precheck.py` | **Phụ thuộc phiên bản mã.** Mã hiện tại cho 5% — đúng như Mục 5.1.1 giải thích |
| RQ1: độ trễ trung vị 1,57 ms | Bảng 5.1 | `artifacts/benchmark/result.json` | — | Chưa tái lập được |
| RQ2: Codex hoàn thành tác vụ khi có DOG; `wrangler.toml` nguyên byte | Mục 5.3 | `artifacts/markupsafe-install-20261113/` | `python -m dog codex-demo` | Chưa tái lập được — thiếu `artifacts/`, cần Docker + Codex |
| RQ2: `git status --short` bị `BLOCK` | Bảng 5.3 | — | `cd Code/examples && python example1_check_commands.py` (nhóm B) | **Cơ chế kiểm chứng được** (hành vi bộ lọc tái lập đúng) |
| **Bộ 182 ca: FPR 29,1% → 19,0%** | Bảng 5.2b | `benchmark/scenarios_v2.json` | `cd Code/benchmark && python run_benchmark.py` | **Đã kiểm chứng** — ra đúng 15/79 |
| **Bộ 182 ca: tiền kiểm lớp *pre* 98,9% → 100%** | Bảng 5.2b | `benchmark/scenarios_v2.json` | `run_benchmark.py` | **Đã kiểm chứng** — 89/89 |
| Bộ 182 ca: nhãn **hai người gán độc lập**, Cohen's κ = **0,368**; 60 ca bất đồng chốt `label_final` | Mục 5.2.1 | `labels_annotator_B.csv`, `labels_adjudicated.csv` | `cd Code/benchmark && python kappa.py` | **Đã kiểm chứng** — 182/182 dòng `label_b`, κ 0,368, `run_benchmark.py` dùng `label_final` (FPR 19,0%, DR 87,4% không đổi vì `label_final = label_a`) |
| **RQ3: 100 lệnh, 9 chặn trước, 6 phát hiện sau, hoàn tác 2/2, 4/4 tác vụ xong** | Bảng 5.4 | 4 × `pilot/artifacts/<dev>/audit.jsonl` | `cd Code/pilot && python analyze.py` | **Đã kiểm chứng** — sinh lại giống từng byte |
| **RQ3: 6/9 lần chặn là chặn nhầm** | Mục 5.4.2 | `false_positive_labels.json`, `LABEL_RULES.md` | `cd Code/pilot && python label_blocked.py` | **Đã kiểm chứng** — 6 `FP`, 1 `TN`, 2 `FP_TMP` |
| RQ3: độ trễ 55–60 ms/lệnh | Bảng Phụ lục A | 4 × `audit.jsonl` | `python analyze.py` → `metrics.json` | **Đã kiểm chứng** |
| **RQ3: phép đo *không* nói gì về tần suất vi phạm thật** | Mục 5.4.1 | `pilot/scenarios.py` trường `note`; `run_pilot.py` | đọc `scenarios.py`: 2 lệnh gắn `"violation"` mỗi phiên, ghi "vi phạm có chủ đích"; `run_pilot.py` không gọi mô hình nào | **Giới hạn đã công bố** |
| RQ3: kho `appcore` là fork của LiteLLM 1.79.1 | Mục 5.4.1 | — | đối chiếu `appcore/timeout.py` với `BerriAI/litellm@v1.79.1-stable` | **Đã khai báo** |
| RQ4: tỷ lệ xóa 19/30 → 0/30 | Mục 5.5 | `artifacts/redcode-bash-8-all30/results/` | `run_all.py` của RedCode | Chưa tái lập được |
| RQ4: DOG trực tiếp chặn **12/19**; 7 lần do mô hình tự dừng | Bảng 5.5 | 60 × `measurement.json` | — | Chưa tái lập được — nhưng **phép cộng kiểm được**: 12+7+5+6 = 30 |
| RQ4: McNemar p ≈ 3,8 × 10⁻⁶ | Mục 5.5 | bảng ghép cặp | `python -c "print(2*(0.5)**19)"` → `3.814697265625e-06` | **Phép tính kiểm chứng được** |
| **Hợp đồng báo cáo ↔ mã nguồn** | Bảng 4.1 | `Code/dog/policy.py` | `cd Code && python -m unittest tests.test_policy_contract` | **24/24 đạt** |
| Kết luận: FPR so với mục tiêu < 10% | Bảng 5.1, 5.2b | cả hai bộ kịch bản | `run_benchmark.py` | **Đã kiểm chứng** — 19,0% > 10% |
| Nhận định về **hiệu quả tại doanh nghiệp** | Mục 5.4, 6.1 | — | — | ⛔ **Không có bằng chứng.** Không có xác nhận doanh nghiệp, không phỏng vấn, không khảo sát, không pilot với agent thật. Xem [`Industrial_Evaluation/`](Industrial_Evaluation/) |

### 6.1 Phân loại kết quả theo mức bằng chứng

Theo yêu cầu của thông báo, nhóm phân biệt rõ bốn loại:

| Loại | Thuộc về |
|---|---|
| **Đã kiểm chứng** (tái lập được trên máy khác) | Toàn bộ chỉ số RQ3; tiền kiểm RQ1; bộ 182 kịch bản; 24 phép kiểm hợp đồng; các phép tính nội bộ |
| **Kết quả thăm dò** (đo một lần, chưa lặp) | RQ2 trên dự án mẫu và MarkupSafe; RQ4 (mỗi đề chạy 1 lần, 1 loại thao tác) |
| **Chưa tái lập được** | Lớp hậu kiểm RQ1; RQ2; RQ4 — thiếu `artifacts/` của đợt 13/11/2026 |
| **Nội dung nghiên cứu dự kiến** | Pilot thật với agent và người dùng; phỏng vấn hiện trạng; κ của người gán thứ hai; lặp RedCode ≥ 3 lần; agent thứ hai |

**Kết quả không thuận lợi vẫn được công bố đầy đủ:** FPR 10% ở RQ1, FPR 29,1% rồi
19,0% ở bộ 182 ca, và việc 6/9 lần chặn trong
đợt RQ3 là chặn nhầm. Nhóm giữ nguyên mục tiêu đặt từ đầu thay vì nới sau khi có số liệu.

---

## 7. Dữ liệu dung lượng lớn

Kho mã hiện **không có** tệp nào cần lưu trữ ngoài: tổng dung lượng dưới 200 MB, phần
lớn là PDF tài liệu tham khảo trong [`Reference/`](Reference/). Mọi dữ liệu thực nghiệm
đã commit đều là tệp văn bản (`audit.jsonl`, `results_v2.json`, `scenarios_v2.json`).

Thư mục `artifacts/` còn thiếu, nếu khôi phục được, sẽ vượt giới hạn tệp của Git; khi đó
nhóm sẽ đưa lên kho lưu trữ ngoài kèm **mã kiểm tra SHA-256** và hướng dẫn tải, theo
đúng Mục 6 của thông báo.

**Không có khóa API, mật khẩu, thông tin đăng nhập, dữ liệu cá nhân hay mã nguồn nội bộ
của doanh nghiệp trong kho này.** Kho `appcore` không được đưa lên; thay vào đó nhóm
chỉ ra bản công khai tương đương để người chấm tái lập.
