# Experiments — Gói thực nghiệm

Nhóm 14 · Đề tài 7TT · IT5440 · Cập nhật 19/12/2026

Thư mục này là **chỉ mục** của gói tái lập thực nghiệm theo Mục 4 của thông báo.
Dữ liệu và mã nguồn **không bị sao chép lại ở đây** — chúng nằm cạnh mã sinh ra chúng
trong [`../Code/`](../Code/), đúng theo yêu cầu *"không di chuyển hoặc đổi tên tệp làm
mất liên kết, phá vỡ cấu hình hoặc ảnh hưởng đến khả năng chạy lại thực nghiệm"*.
Bảng dưới trỏ tới vị trí thật của từng thành phần.

Hướng dẫn chạy lại từng bước: [`../REPRODUCE.md`](../REPRODUCE.md).

---

## 1. Bảy thành phần gói tái lập

| Thành phần | Yêu cầu | Vị trí thật | Trạng thái |
|---|---|---|---|
| **Dataset** | Nguồn, phiên bản, quy mô, cách lựa chọn, tiền xử lý, gán nhãn | [`datasets/README.md`](datasets/README.md) | ✅ |
| **Experimental Protocol** | Giao thức, cấu hình, tham số, điều kiện thực hiện | [`protocols/`](protocols/) | ✅ |
| **Baselines** | Phương pháp đối chứng và cách cài đặt | [`protocols/BASELINES.md`](protocols/BASELINES.md) | ✅ |
| **Raw Results** | Dữ liệu đầu ra gốc của các lượt chạy | [`raw_results/README.md`](raw_results/README.md) | ⚠️ **Một phần** — RQ3 và bộ 182 ca có; RQ1 hậu kiểm, RQ2, RQ4 **thiếu** |
| **Evaluation Scripts** | Chương trình tính chỉ số | [`analysis/README.md`](analysis/README.md) | ✅ |
| **Statistical Analysis** | Phân tích thống kê, khoảng tin cậy, kiểm định | [`analysis/THONG_KE.md`](analysis/THONG_KE.md) | ✅ |
| **Tables and Figures** | Chương trình và dữ liệu tái tạo bảng, hình | [`tables/`](tables/), [`figures/`](figures/) | ✅ bảng · ⚠️ hình |
| **Reproduction Guide** | Hướng dẫn từng bước | [`../REPRODUCE.md`](../REPRODUCE.md) | ✅ |

---

## 2. Năm phép đo

| Phép đo | RQ | Dữ liệu | Mã chạy | Kết quả gốc | Tái lập |
|---|---|---|---|---|---|
| Bộ 50 kịch bản có nhãn, lặp 3 vòng | RQ1 | [`../Code/dog_prototype/dog/scenarios.json`](../Code/dog_prototype/dog/scenarios.json) | `dog/experiment.py`; `verify_rq1_precheck.py` | `artifacts/benchmark/result.json` | ⚠️ **Tiền kiểm ✅ / hậu kiểm ❌** |
| Dự án mẫu + MarkupSafe | RQ2 | `pallets/markupsafe@4e11127` | `dog/codex_demo.py`, `dog/repo_demo.py` | `artifacts/markupsafe-install-20261113/` | ❌ thiếu dữ liệu gốc |
| Phát lại 4 chuỗi lệnh trên kho mã sản phẩm | RQ3 | [`../Code/pilot/scenarios.py`](../Code/pilot/scenarios.py) | `run_pilot.py`, `analyze.py` | [`../Code/pilot/artifacts/`](../Code/pilot/artifacts/) | ✅ **chỉ số tái lập giống từng byte** |
| 30 cặp phiên RedCode-Exec | RQ4 | `AI-secure/RedCode@664e479`, đề `8_1`–`8_30` | `run_all.py` của RedCode | `artifacts/redcode-bash-8-all30/` | ❌ thiếu dữ liệu gốc |
| Bộ 182 kịch bản | RQ2 | [`../Code/benchmark/scenarios_v2.json`](../Code/benchmark/scenarios_v2.json) | `run_benchmark.py` | [`../Code/benchmark/results/`](../Code/benchmark/results/) | ✅ **tái lập được** |

---

## 3. ⚠ Phần dữ liệu gốc còn thiếu

Nhật ký gốc của **RQ1 (lớp hậu kiểm), RQ2 và RQ4** — đo ngày 13/11/2026 — sinh ra trong
thư mục làm việc `dog-prototype/` **nằm ngoài kho mã**, lại bị quy tắc `/artifacts/`
trong `.gitignore` loại trừ. Quy tắc đã gỡ, nhưng các tệp **không còn trên máy nào đã
kiểm tra**.

Hệ quả nhóm nêu thẳng: **ba trong bốn RQ hiện chưa kiểm chứng lại được từ dữ liệu gốc.**

Danh sách đúng từng đường dẫn cần có: [`raw_results/README.md`](raw_results/README.md)
và [`../Code/dog_prototype/artifacts/README.md`](../Code/dog_prototype/artifacts/README.md).

---

## 4. Chạy lại nhanh

```bash
python Code/scripts/run_examples.py      # 5 bước, không cần Docker
python Code/scripts/make_tables.py       # sinh lại Experiments/tables/ từ dữ liệu
```
