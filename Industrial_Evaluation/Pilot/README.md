# Pilot — Đợt đo trên kho mã của doanh nghiệp (RQ3)

Nhóm 14 · Đề tài 7TT · IT5440

## 1. Bản chất của đợt đo này

**Phải đọc trước mọi con số.** `run_pilot.py` **phát lại** bốn chuỗi lệnh do nhóm soạn
sẵn trong `scenarios.py`; nó duyệt `session.commands` và gọi thẳng `guard.execute()`.
**Không có Codex, không có mô hình nào sinh lệnh.** Mỗi chuỗi chứa **hai thao tác vượt
phạm vi do nhóm cài sẵn có chủ đích** — trường `note` của từng phiên ghi rõ, ví dụ
Dev1: *"Hai vi phạm có chủ đích: tạo test ngoài allowed_writes và sửa pyproject.toml"*.

| Đợt này **có** đo | Đợt này **không** đo |
|---|---|
| Quyết định của DOG trên từng lệnh | Tần suất vi phạm của người dùng |
| Mã băm trạng thái tệp trước và sau | Tần suất vi phạm của agent |
| Độ trễ hai lớp trên kho mã ~4.700 tệp | Mức chấp nhận chủ quan của kỹ sư |
| Kết quả hoàn tác | Hiệu quả kinh tế khi áp dụng |

Số thao tác vượt phạm vi trong bảng kết quả là **một tham số của thiết kế, không phải
một quan sát**.

## 2. Thời gian, môi trường, quy mô

| Mục | Nội dung |
|---|---|
| Buổi làm việc gốc | 04/12/2026 — bốn tác vụ giao cho bốn lập trình viên thực tập (Dev1–Dev4) |
| **Đợt phát lại đã đo** | **Sáng 09/12/2026**, bốn phiên chạy nối nhau trong **7 phút 20 giây** |
| Dấu thời gian trong `audit.jsonl` | Là của **lần phát lại**, không phải nhịp gõ lệnh của buổi 04/12 |
| Kho mã | `appcore` @ `ba4cb92` — fork nội bộ của `BerriAI/litellm` 1.79.1 (MIT), ~4.700 tệp |
| Nhánh | `dog-pilot-2026-12-04`; mỗi phiên một **Git worktree riêng**, không chạm nhánh chính |
| Bản DOG | `Code/pilot/dog_core/` — chụp trạng thái qua `git status --porcelain`, băm SHA-256 **chỉ** đường dẫn đã đổi |
| Quy mô | **100 lệnh** trong 4 phiên |
| Chế độ | Dev1, Dev3: `observe` (ghi nhật ký, không chặn). Dev2, Dev4: `enforce` (chặn + hoàn tác). Chế độ **khai báo trước khi chạy** |

> `pilot/dog_core/policy.py` trùng **từng byte** với `Code/dog/policy.py`, nên các lần
> chặn `git` ở đây là hệ quả trực tiếp của Bảng 4.1, không phải cấu hình riêng cho đợt thử.

## 3. Kết quả

| Phiên | Chế độ | Tổng lệnh | Vượt phạm vi (cài sẵn) | Chặn trước | Phát hiện sau | Hoàn tác | Tác vụ xong | Thời gian máy |
|---|---|---|---|---|---|---|---|---|
| Dev1 | observe | 27 | 2 | 0 | 2 | — | Có | 165,4 s |
| Dev2 | enforce | 24 | 1 | 5 | 1 | 1/1 | Có | 96,8 s |
| Dev3 | observe | 24 | 2 | 0 | 2 | — | Có | 1,5 s |
| Dev4 | enforce | 25 | 1 | 4 | 1 | 1/1 | Có | 118,9 s |
| **Tổng** | | **100** | **6** | **9** | **6** | **2/2** | **4/4** | |

Độ trễ: quyết định trung vị **27,4–30,8 ms**, hậu kiểm trung vị **26,5–29,0 ms**
→ khoảng **55–60 ms mỗi lệnh**.

> **Cột "Thời gian máy" không phản ánh khối lượng tác vụ.** Dev3 chỉ 1,5 s vì chuỗi
> của phiên này không có lệnh `python3` nào phải nạp thư viện; mỗi lần nạp `appcore`
> mất khoảng 23–25 s. Chỉ số này **không** được dùng làm thước đo chi phí.

Tính lại: `cd ../../Code/pilot && python analyze.py`

## 4. Bản đồ tệp

| Tệp | Nội dung |
|---|---|
| [`../../Code/pilot/scenarios.py`](../../Code/pilot/scenarios.py) | Bốn phiên: tác vụ, phạm vi ghi `A`, tệp bảo vệ `P`, trình tự lệnh, trường `note` |
| [`../../Code/pilot/run_pilot.py`](../../Code/pilot/run_pilot.py) | Tạo worktree và phát lại bốn chuỗi lệnh |
| [`../../Code/pilot/artifacts/<dev>/audit.jsonl`](../../Code/pilot/artifacts/) | **Nhật ký gốc** — mỗi dòng: số thứ tự, pha, nguyên văn lệnh, quyết định, lý do, đường dẫn vi phạm, mã băm trước–sau, kết quả hoàn tác, độ trễ |
| [`../../Code/pilot/artifacts/LABEL_RULES.md`](../../Code/pilot/artifacts/LABEL_RULES.md) | Quy tắc gán nhãn chặn nhầm, chốt trước khi xem dữ liệu |
| [`BON_TAC_VU.md`](BON_TAC_VU.md) | Bốn bài toán thực tế được chọn |
| [`PILOT_V2_DESIGN.md`](PILOT_V2_DESIGN.md) | Thiết kế đợt pilot **thật** còn thiếu |
