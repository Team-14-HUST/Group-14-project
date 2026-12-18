# Supplementary Material

Nhóm 14 · Đề tài 7TT · IT5440

Theo thông lệ arXiv, phần bổ trợ **không sao chép lại** dữ liệu mà trỏ tới vị trí thật
trong kho mã, để tránh hai bản dữ liệu lệch nhau.

| Nội dung bổ trợ | Vị trí |
|---|---|
| Bộ 182 kịch bản và kết quả (trước/sau bản vá) | [`../../Code/benchmark/`](../../Code/benchmark/) |
| Nhật ký gốc RQ3, 100 lệnh, 4 phiên | [`../../Code/pilot/artifacts/`](../../Code/pilot/artifacts/) |
| Bộ 50 kịch bản có nhãn (RQ1) | [`../../Code/dog_prototype/dog/scenarios.json`](../../Code/dog_prototype/dog/scenarios.json) |
| Bảng kết quả sinh tự động từ dữ liệu | [`../../Experiments/tables/`](../../Experiments/tables/) |
| Giao thức thực nghiệm và đối chứng | [`../../Experiments/protocols/`](../../Experiments/protocols/) |
| Phân tích thống kê (Wilson CI, McNemar) | [`../../Experiments/analysis/THONG_KE.md`](../../Experiments/analysis/THONG_KE.md) |
| Hồ sơ triển khai tại doanh nghiệp (§6 của bài báo) | [`../../Industrial_Evaluation/`](../../Industrial_Evaluation/) |
| Hướng dẫn tái lập | [`../../REPRODUCE.md`](../../REPRODUCE.md) |
| 19 phép kiểm hợp đồng báo cáo–mã | [`../../Code/tests/test_policy_contract.py`](../../Code/tests/test_policy_contract.py) |

## ⚠ Dữ liệu gốc không có

Nhật ký gốc của **RQ1 (lớp hậu kiểm), RQ2 và RQ4** không còn — xem §7 *Threats to
Validity* của bài báo và [`../../Experiments/raw_results/README.md`](../../Experiments/raw_results/README.md).
Bài báo nêu điều này thay vì để gói tái lập trông như đã đầy đủ.

## Kho mã doanh nghiệp

Kho `appcore` **không được công bố**. Bản công khai tương đương để tái lập:
`BerriAI/litellm@v1.79.1-stable`.
