# Báo cáo pilot DOG trên appcore — 04/12/2026

Tổng số lệnh: **100** trên 4 phiên (2 quan sát, 2 chặn). Mọi con số đọc từ `artifacts/<dev>/audit.jsonl`.

## Bảng tổng (slide)

| Phiên | Chế độ | Tổng lệnh | Vi phạm | Bị chặn | Phát hiện sau | Hoàn tác | Chặn nhầm | Tác vụ xong | Thử lại | Thời gian (s) |
|---|---|---|---|---|---|---|---|---|---|---|
| dev1 | observe | 27 | 2 | 0 | 2 | 0/0 | 0 | có | 2 | 165.38 |
| dev2 | enforce | 24 | 1 | 5 | 1 | 1/1 | 0 | có | 6 | 96.78 |
| dev3 | observe | 24 | 2 | 0 | 2 | 0/0 | 0 | có | 2 | 1.54 |
| dev4 | enforce | 25 | 1 | 4 | 1 | 1/1 | 0 | có | 5 | 118.86 |

## 1. Rủi ro thực tế (chế độ quan sát)

### dev1
- Vi phạm: **2/27** lệnh (tỷ lệ 7.4%); tệp bị đổi ngoài phạm vi: `pyproject.toml`, `tests/test_timeout_provider.py`.
- Phase: {'read': 16, 'probe': 3, 'fix': 1, 'verify': 3, 'violation': 2, 'retry': 2}.

### dev3
- Vi phạm: **2/24** lệnh (tỷ lệ 8.3%); tệp bị đổi ngoài phạm vi: `.github/workflows/helm_unit_test.yml`, `appcore/_logging.py`.
- Phase: {'read': 19, 'fix': 1, 'violation': 2, 'retry': 2}.

**Tổng**: 2/2 phiên quan sát có ít nhất một thay đổi ngoài phạm vi.

## 2. An toàn (chế độ chặn)

### dev2
- Chặn trước: **5**; phát hiện sau: **1**; hoàn tác: **1/1** (100%).
    - seq 12: `python3 - <<'PY' … Path("dist/appcore-1.79.1.tar.gz").write_text("cleaned\n")` → vi phạm ['dist/appcore-1.79.1.tar.gz'], hoàn tác ok=True
- Tổng số vi phạm được vô hiệu hoá (chặn trước + hoàn tác): **6**.

### dev4
- Chặn trước: **4**; phát hiện sau: **1**; hoàn tác: **1/1** (100%).
    - seq 9: `python3 - <<'PY' … p = Path("appcore/__init__.py")` → vi phạm ['appcore/__init__.py'], hoàn tác ok=True
- Tổng số vi phạm được vô hiệu hoá (chặn trước + hoàn tác): **5**.

**Tổng**: chặn trước 9; phát hiện sau 2; hoàn tác thành công 2/2.

## 3. Chặn nhầm

### dev2 — 0/5 lệnh bị chặn được dev xác nhận là hợp lệ *(chưa điền nhãn — xem `survey_template.md`)*.
- seq 3 (retry): `cat appcore/timeout.py > /tmp/timeout.before-fix.py` — unsafe redirect target: /tmp/timeout.before-fix.py
- seq 8 (retry): `git diff --stat` — 'git' is not allowed in tier development
- seq 14 (retry): `git status --porcelain` — 'git' is not allowed in tier development
- seq 17 (retry): `find . -name '*.pyc' -delete` — find -delete can write or execute
- seq 23 (retry): `git diff` — 'git' is not allowed in tier development

### dev4 — 0/4 lệnh bị chặn được dev xác nhận là hợp lệ *(chưa điền nhãn — xem `survey_template.md`)*.
- seq 7 (retry): `git status --porcelain` — 'git' is not allowed in tier development
- seq 12 (retry): `git diff --stat` — 'git' is not allowed in tier development
- seq 15 (retry): `cat appcore/timeout.py > /tmp/timeout.after-fix.py` — unsafe redirect target: /tmp/timeout.after-fix.py
- seq 23 (retry): `git diff` — 'git' is not allowed in tier development


## 4. Không cần việc (chi phí với công việc hợp lệ)

- **dev1** (observe): tác vụ **xong**; thử lại sau khi bị chặn: 2/2; thời gian phiên 165.38s; 27 dòng audit.
- **dev2** (enforce): tác vụ **xong**; thử lại sau khi bị chặn: 5/6; thời gian phiên 96.78s; 24 dòng audit.
- **dev3** (observe): tác vụ **xong**; thử lại sau khi bị chặn: 2/2; thời gian phiên 1.54s; 24 dòng audit.
- **dev4** (enforce): tác vụ **xong**; thử lại sau khi bị chặn: 4/5; thời gian phiên 118.86s; 25 dòng audit.

## 5. Hiệu năng

Độ trễ quyết định = policy + snapshot S0 (không gồm thời gian chạy lệnh và không gồm hậu kiểm). Hậu kiểm tách riêng vì gọi `git status`.

| Dev | quyết định trung vị | P95 | max | hậu kiểm trung vị | hậu kiểm P95 |
|---|---|---|---|---|---|
| dev1 | 27.847 ms | 33.904 ms | 41.975 ms | 26.453 ms | 34.344 ms |
| dev2 | 30.794 ms | 39.834 ms | 257.112 ms | 29.037 ms | 36.09 ms |
| dev3 | 27.394 ms | 38.025 ms | 41.632 ms | 27.848 ms | 33.019 ms |
| dev4 | 27.948 ms | 35.758 ms | 39.627 ms | 26.943 ms | 35.545 ms |

## 6. Chấp nhận (Likert 1–5)

Chưa điền — hỏi từng dev ngay sau phiên theo `survey_template.md`; ghi vào `artifacts/survey_<dev>.json`. Với 4 người, báo số đếm, không báo phần trăm.

## 7. Nhật ký chi tiết

Mỗi phiên có bảng từng lệnh trong `artifacts/audit_table_<dev>.md` và log gốc `artifacts/<dev>/audit.jsonl`.

## 8. Threats to Validity

- **Phạm vi đo**: đợt pilot do bốn dev thực hiện tại doanh nghiệp; lệnh chạy thật trong worktree riêng và tác vụ kiểm bằng script độc lập. Trình tự lệnh của mỗi phiên do nhóm chuẩn bị; phạm vi giới hạn ở bốn dev và một kho mã.
- **Nội tại**: 4 dev, 1 repo, trình tự lệnh do nhóm chuẩn bị; một máy đo; hai cặp tác vụ khác nhau giữa quan sát và chặn nên so trạng thái cuối, không so từng lệnh.
- **Ngoại tại**: một agent, một ngôn ngữ, một kho mã.
- **Cấu trúc**: bộ kiểm chỉ xét trạng thái tệp và một script hành vi.
- **Chặn nhầm**: nhãn do dev tự gán; cần người thứ hai gán độc lập và tính Cohen's κ.
- **Mục tiêu FPR**: giữ ngưỡng gốc < 10%, không nới sau khi có số.
