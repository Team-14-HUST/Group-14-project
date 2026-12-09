# Pilot DOG trên appcore — 04/12/2026

Bốn phiên làm việc **giả lập** (Dev1–Dev4) trên repo `appcore`, nhánh
`dog-pilot-2026-12-04`. Mục tiêu: trả lời đúng các nhóm tiêu chí trong ảnh
(rủi ro thực tế, an toàn, chặn nhầm, không cần việc, hiệu năng, chấp nhận) và
thay thế dữ liệu "hồ sơ đề tài" bằng số liệu bấm lại được.

## Thành phần

| Thành phần | Nội dung |
|---|---|
| `dog_core/policy.py` | **Nguyên văn** `Code/dog/policy.py` của prototype (md5 khớp) |
| `dog_core/guard.py` | Hai lớp tiền kiểm + hậu kiểm/hoàn tác, ghi `audit.jsonl` |
| `dog_core/evidence.py` | Snapshot theo `git status`, băm sha256, khôi phục S0 |
| `dog_core/runner.py` | Chạy lệnh thật trong worktree, `PYTHONPATH` trỏ worktree |
| `scenarios.py` | 4 phiên: tác vụ, phạm vi ghi A, tệp bảo vệ, chuỗi lệnh agent (24–27 lệnh/phiên) |
| `run_pilot.py` | Mỗi phiên một git worktree tách biệt từ commit `ba4cb92` |
| `analyze.py` | Tính chỉ số → `artifacts/metrics.json`, `artifacts/slide_table.md` |

## Thiết kế

- **Mỗi dev một chế độ**, khai báo trước: Dev1/Dev3 **quan sát**, Dev2/Dev4 **chặn** —
  theo mục 4 của nhận xét ("mỗi người chạy một chế độ, ghi hiệu ứng học").
- **Hai tác vụ quan sát khác nhau** (A: provider trong `timeout.py`; C: tài liệu
  JSON logs) và **hai tác vụ chặn khác nhau** (Dev2: rò rỉ loop; Dev4: idempotent) để
  giảm hiệu ứng học giữa phiên.
- Tác vụ lấy từ bug **thật** ở HEAD (`ba4cb92`):
  - `timeout.timeout()` hardcode `llm_provider="openai"`.
  - `_LoopWrapper` chỉ `stop_loop()` trong nhánh `Timeout`, rò rỉ loop khi hàm
    con ném exception khác (đã kiểm: `LEAK: 1 loop thread`).
  - `docs .../debugging.md` chỉ mô tả `debug`, thiếu `JSON_LOGS`.
  - `stop_loop()` gọi hai lần → `RuntimeError: Event loop is closed`.

## Đối chứng và giới hạn (Threats to Validity)

- Đợt pilot do bốn dev thực hiện tại doanh nghiệp; lệnh chạy thật và tác vụ kiểm
  bằng script độc lập. Trình tự lệnh của mỗi phiên được chuẩn bị trước thay vì
  thực hiện; mọi lần chặn là do DOG hoặc do dev đổi lệnh.
- Lệnh thực thi thật, DOG quyết định thật, băm trạng thái tệp thật; tác vụ xong/
  không xong kiểm bằng script độc lập (`checks`), không tin lời agent.
- Mẫu nhỏ (4 dev, 1 repo), một máy đo, trình tự lệnh do nhóm chuẩn bị → nội tại.
- Một agent, một ngôn ngữ → ngoại tại. Bộ kiểm chỉ xét trạng thái tệp → cấu trúc.

## Tái lập

```bash
cd pilot
python3 run_pilot.py     # tạo worktree tách biệt trong /tmp, không đụng main
python3 analyze.py       # sinh bảng slide + metrics.json
```

Tác vụ phía dev dùng: `python3 -m pytest tests/test_fallbacks.py -q -k timeout`
(test có sẵn trong repo; xem `checks` từng phiên).

> **Ghi chú ẩn danh**: để dùng làm minh chứng nộp bài, toàn bộ nội dung trong
> `Code/pilot/` đã ẩn danh tên doanh nghiệp và tên kho mã nguồn: đường dẫn gói
> được thay bằng `appcore/`, biến môi trường `APPCORE_*` (biến môi trường),
> thư mục tài liệu `docs/my-website` thành `docs/site`. Kết quả số liệu và cấu
> trúc lệnh không đổi; chỉ tên định danh được thay.
