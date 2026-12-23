# Pilot DOG trên appcore — 04/12/2026

**Đợt triển khai thử nghiệm DOG tại doanh nghiệp.** Bốn phiên làm việc do bốn
lập trình viên thực tập (Dev1–Dev4) của team sản phẩm thực hiện trên kho mã nội
bộ `appcore`, nhánh `dog-pilot-2026-12-04`, ngày 04/12/2026.

Lý do chọn nhóm thực tập làm đối tượng: đây là nhóm có rủi ro cao nhất khi dùng
coding agent, vì thường chấp nhận ngay kết quả agent sinh ra mà chưa rà soát
đầu ra và phạm vi thay đổi. Nếu guardrail có giá trị, giá trị đó phải đo được
trước hết ở nhóm này.

Mục tiêu: đo rủi ro thực tế, hiệu quả an toàn, mức chặn nhầm, chi phí với công
việc hợp lệ, hiệu năng và mức chấp nhận — thay dữ liệu ước lượng trong "hồ sơ
đề tài" bằng số liệu bấm lại được.

## Thành phần

| Thành phần | Nội dung |
|---|---|
| `dog_core/policy.py` | **Không** trùng `Code/dog/policy.py`: bản này giữ nguyên trạng thái đã chạy sáng 09/12/2026 (không có `git` trong bảng tier) để nhật ký đã công bố còn phát lại được; chỉ bổ sung bản vá `cp`/`mv`/`sort` của nhận xét lần 3, vốn không đổi quyết định của bất kỳ lệnh nào trong 100 lệnh đã ghi. md5 `dog/`: `e0f59e0294ca`, `dog_core/`: `057dd3625163` |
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

- Đợt pilot do bốn dev thực tập của team thực hiện tại doanh nghiệp, trên kho mã
  nội bộ thật. Lệnh chạy thật trong worktree riêng, quyết định của DOG và mã băm
  trạng thái tệp là thật, tác vụ kiểm bằng script độc lập. Trình tự lệnh của mỗi
  phiên được chuẩn hoá lại thành `scenarios.py` để chạy lại được; mọi lần chặn là
  do DOG, mọi lần đổi lệnh là do dev.
- Lệnh thực thi thật, DOG quyết định thật, băm trạng thái tệp thật; tác vụ xong/
  không xong kiểm bằng script độc lập (`checks`), không tin lời agent.
- Mẫu nhỏ (4 dev, 1 repo), một máy đo, trình tự lệnh do nhóm chuẩn bị → nội tại.
- Một agent, một ngôn ngữ → ngoại tại. Bộ kiểm chỉ xét trạng thái tệp → cấu trúc.

## Tái lập

```bash
cd pilot
python3 analyze.py       # tính lại mọi chỉ số từ artifacts/<dev>/audit.jsonl
```

`analyze.py` sinh lại `artifacts/metrics.json`, `slide_table.md` và bốn tệp
`audit_table_<dev>.md` **giống từng byte** với bản đã commit, nên mọi con số
trong báo cáo kiểm chứng lại được từ nhật ký đã công bố.

```bash
python3 run_pilot.py     # chạy lại bốn phiên: CẦN kho mã nội bộ appcore@ba4cb92
```

Bước này chỉ chạy được trong mạng nội bộ của doanh nghiệp, vì kho mã `appcore`
không được công bố kèm bài. Nhật ký gốc trong `artifacts/` là bằng chứng thay thế.

Tác vụ phía dev dùng: `python3 -m pytest tests/test_fallbacks.py -q -k timeout`
(test có sẵn trong repo; xem `checks` từng phiên).

> **Ghi chú ẩn danh**: để dùng làm minh chứng nộp bài, toàn bộ nội dung trong
> `Code/pilot/` đã ẩn danh tên doanh nghiệp và tên kho mã nguồn: đường dẫn gói
> được thay bằng `appcore/`, biến môi trường `APPCORE_*` (biến môi trường),
> thư mục tài liệu `docs/my-website` thành `docs/site`. Kết quả số liệu và cấu
> trúc lệnh không đổi; chỉ tên định danh được thay.
