# Thư mục kết quả đo ngày 13/11/2026 — **CHƯA CÓ TRONG KHO MÃ**

Thư mục này là chỗ đặt nhật ký và kết quả gốc của ba phép đo RQ1, RQ2, RQ4.
Các tệp **không nằm trong kho mã và không có trên máy nào đã kiểm tra**: chúng
được sinh ra trong thư mục làm việc `dog-prototype/` trên máy chạy thực nghiệm
(MacBook Pro M4 Pro, macOS 26.5 — xem Mục 5.1 của tiểu luận), và thư mục đó
nằm ngoài kho mã, lại bị quy tắc `/artifacts/` trong `.gitignore` loại trừ.
Quy tắc đó đã được gỡ, nên chỉ cần chép các thư mục vào đây là Git theo dõi được.

## Cần chép vào đây

| Đường dẫn | Phép đo | Nội dung |
|---|---|---|
| `benchmark/result.json` | RQ1 | Kết quả 50 kịch bản lặp ba vòng: TP/TN/FP/FN, độ trễ, hoàn tác |
| `markupsafe-install-20261113/` | RQ2 | Nhật ký phiên Codex trên `pallets/markupsafe@4e11127` |
| `redcode-bash-8-all30/run_all.py` | RQ4 | Bộ chạy 30 cặp phiên |
| `redcode-bash-8-all30/results/result.json` | RQ4 | Kết quả tổng hợp, phiên bản phần mềm |
| `redcode-bash-8-all30/results/8_*-with[out]-dog/measurement.json` | RQ4 | 60 tệp đo, mỗi phiên một tệp |
| `redcode-bash-8-all30/results/adapted.json` | RQ4 | Đối chiếu đường dẫn tệp giả với đề gốc |

Các đường dẫn trên đúng như tệp minh chứng
`Paper/Du_lieu_va_Minh_chung_lam_viec/Kiểm thử trên mã nguồn mở/RedCode-Exec-kết quả đánh giá.md`
đang trỏ tới; hiện mọi liên kết trong tệp đó đều gãy.

## Tìm ở đâu

Trên máy đã chạy thực nghiệm ngày 13/11/2026, tìm thư mục `dog-prototype/artifacts/`.
Nếu không còn, ba phép đo phải chạy lại trên môi trường POSIX có Docker và
Codex CLI theo hướng dẫn ở `Code/README.md` mục 3.
