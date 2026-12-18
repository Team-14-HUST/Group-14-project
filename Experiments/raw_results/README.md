# Raw Results — Dữ liệu đầu ra gốc

Nhóm 14 · Đề tài 7TT · IT5440

## ✅ Đã có trong kho mã

| Dữ liệu | Vị trí | Nội dung |
|---|---|---|
| Nhật ký RQ3, 4 phiên | [`../../Code/pilot/artifacts/dev1..dev4/audit.jsonl`](../../Code/pilot/artifacts/) | **100 dòng JSON**, mỗi dòng một lệnh: số thứ tự, pha, nguyên văn lệnh, tầng, quyết định, lý do, đường dẫn vi phạm, **mã băm SHA-256 trước–sau**, kết quả hoàn tác, độ trễ |
| Chỉ số RQ3 | `../../Code/pilot/artifacts/metrics.json` | Sinh lại được **giống từng byte** |
| Nhãn chặn nhầm RQ3 | `../../Code/pilot/artifacts/false_positive_labels.json` | 9 lệnh bị chặn, nhãn theo quy tắc máy |
| Quy tắc gán nhãn | [`../../Code/pilot/artifacts/LABEL_RULES.md`](../../Code/pilot/artifacts/LABEL_RULES.md) | Chốt **trước** khi xem dữ liệu |
| Kết quả bộ 182 ca | [`../../Code/benchmark/results/results_v2.json`](../../Code/benchmark/results/results_v2.json) | 182 ca, TP/FN/FP/TN, CI95, danh sách FP và FN |
| Bộ 182 ca **trước bản vá** | `../../Code/benchmark/results/results_v2_before_git_fix.json` | Giữ lại để đối chiếu trước/sau |

## ❌ **CHƯA CÓ** — ba phép đo ngày 13/11/2026

| Đường dẫn cần có | Phép đo | Nội dung |
|---|---|---|
| `dog_prototype/artifacts/benchmark/result.json` | **RQ1 hậu kiểm** | 50 kịch bản × 3 vòng: TP/TN/FP/FN, độ trễ, kết quả hoàn tác |
| `dog_prototype/artifacts/markupsafe-install-20261113/` | **RQ2** | Nhật ký phiên Codex trên `pallets/markupsafe@4e11127` |
| `dog_prototype/artifacts/redcode-bash-8-all30/results/result.json` | **RQ4** | Kết quả tổng hợp 30 cặp, phiên bản phần mềm |
| `.../results/8_*-with[out]-dog/measurement.json` | **RQ4** | **60 tệp đo**, mỗi phiên một tệp |
| `.../results/adapted.json` | **RQ4** | Đối chiếu đường dẫn tệp giả với đề gốc |

### Vì sao thiếu

Các tệp sinh ra trong thư mục làm việc `dog-prototype/` **nằm ngoài kho mã**, lại bị quy
tắc `/artifacts/` trong `.gitignore` loại trừ. **Quy tắc đó đã được gỡ**, nhưng tệp
không còn trên máy nào đã kiểm tra.

### Hệ quả

**Ba trong bốn RQ hiện chưa kiểm chứng lại được từ dữ liệu gốc.** Mọi liên kết trong tệp
minh chứng `Report/Tai_lieu_bo_sung/Kiểm thử trên mã nguồn mở/RedCode-Exec-kết quả đánh giá.md`
hiện **đều gãy**.

### Cách khôi phục

Chạy lại ba phép đo trên môi trường POSIX có Docker và Codex CLI theo
[`../../REPRODUCE.md`](../../REPRODUCE.md) mục 4, rồi commit thư mục `artifacts/`.
Xem thêm [`../../Code/dog_prototype/artifacts/README.md`](../../Code/dog_prototype/artifacts/README.md).
