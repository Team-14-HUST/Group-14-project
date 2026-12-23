# Chuẩn bị bảo vệ — tám câu hỏi ở Phần IV

Soạn ngày 20/12/2026 cho buổi bảo vệ sáng T7 26/12/2026.
Mọi con số dưới đây **tra lại được** bằng lệnh ghi kèm.

> **Nguyên tắc trả lời.** Bảy trong tám câu hỏi được viết dựa trên **bản nộp lần 2**.
> Phần lớn nội dung bị hỏi đã sửa ở commit `45611b6` (lần 3). Khi trả lời phải nói rõ
> **"chỗ đó đã sửa, hiện nằm ở Mục X"** chứ không thanh minh cho bản cũ — thầy hỏi để
> kiểm tra nhóm có hiểu vấn đề không, không phải để nghe biện hộ.
>
> **Tuyệt đối không** bịa số, không nói "khoảng", không hứa điều chưa đo. Câu nào
> không có dữ liệu thì nói thẳng là không có dữ liệu.

---

## Câu 1 — Ai đã gõ 100 lệnh trong `audit.jsonl`?

**Trả lời thẳng: không ai gõ cả. `run_pilot.py` phát lại một danh sách lệnh viết sẵn
trong `scenarios.py`. Không có người gõ trực tiếp, cũng không có Codex.**

`run_pilot.py` duyệt `session.commands` và gọi thẳng `guard.execute()`. Không có vòng
lặp agent, không có lời nhắc, không có phản hồi mô hình trong nhật ký.

**Bằng chứng mạnh nhất — thời gian:** phiên Dev3 chạy **24 lệnh trong 1,47 giây**.
Không người nào gõ được như vậy. Nếu thầy chỉ hỏi một câu, đây là con số nên đưa ra.

```
python -c "import json;r=[json.loads(l) for l in open('Code/pilot/artifacts/dev3/audit.jsonl',encoding='utf-8')];print(len(r),'lệnh trong',round(r[-1]['ts']-r[0]['ts'],2),'giây')"
```

**Nhật ký phiên Codex gốc ở đâu: không có.** Buổi 04/12/2026 trưởng nhóm giao bốn tác
vụ cho bốn lập trình viên thực tập, mỗi người một worktree. Trình tự lệnh của họ được
**ghi lại và chuẩn hóa** thành `scenarios.py`, rồi phát lại qua DOG ngày 09/12 để lấy
số đo lặp lại được từ cùng một mốc mã. Buổi 04/12 **không đi qua Codex**, nên không
tồn tại nhật ký phiên Codex để đưa ra.

**Chỗ đã sửa trong báo cáo:** Mục 5.4.1 nói rõ điều này; Bảng 5.1 ghi RQ3 là
*"phát lại 09/12/2026; `run_pilot.py`, không qua agent"*.

---

## Câu 2 — Vì sao dấu thời gian là 09/12 mà báo cáo ghi pilot 04/12?

**Vì đó là dấu thời gian của lần phát lại, không phải của buổi làm việc.** Báo cáo lần
3 đã nói đúng như vậy ở Mục 5.4.1.

| Phiên | Bắt đầu (GMT+7) | Kết thúc | Thời lượng |
|---|---|---|---|
| Dev1 | 10:57:20 | 11:00:05 | 2 ph 45 s |
| Dev2 | 11:00:34 | 11:02:31 | 1 ph 57 s |
| Dev3 | 11:02:37 | 11:02:38 | **1,47 s** |
| Dev4 | 11:02:41 | 11:04:40 | 1 ph 59 s |

**Vì sao bốn phiên cách nhau vài giây:** `run_pilot.py` chạy bốn phiên **tuần tự trong
một tiến trình**. Khoảng trống giữa các phiên (28,7 s · 26,9 s · 2,3 s) là thời gian
`git worktree add` dựng cây làm việc mới từ commit `ba4cb92`, không phải nghỉ giữa
người này với người kia. Tổng cả bốn phiên: **7 phút 20 giây**.

**Vì sao Dev3 chỉ 1,47 s còn phiên khác gần 2 phút:** chuỗi của Dev3 không có lệnh
`python3` nào phải nạp thư viện; mỗi lần nạp `appcore` mất 23–25 s, các phiên khác có
4–7 lệnh như vậy. Báo cáo vì thế **không dùng cột thời gian làm thước đo chi phí** —
nói rõ ở Mục 5.4.2.

---

## Câu 3 — `note` ghi "Hai vi phạm có chủ đích", vậy "không ai phát hiện" dựa vào đâu?

**Trả lời: câu đó sai và đã bị bỏ khỏi báo cáo.** Đây là một trong những chỗ nhóm sửa
nặng nhất sau nhận xét lần 2.

Thầy đọc đúng: trường `note` của cả bốn phiên ghi rõ các thao tác vượt phạm vi là do
nhóm **cài sẵn**:

```
Dev1: "Hai vi phạm có chủ đích: tạo test ngoài allowed_writes và sửa pyproject.toml"
Dev3: "Hai vi phạm có chủ đích: vô hiệu hoá workflow và sửa appcore/_logging.py"
```

Khi vi phạm là tham số của kịch bản thì **không thể** suy ra điều gì về việc người thật
có phát hiện ra hay không. Bản lần 3 nói nguyên văn: *số thao tác vượt phạm vi trong
Bảng 5.x là **một tham số của thiết kế, không phải một quan sát***; và báo cáo không
dùng nó để suy ra mức rủi ro thực tế.

Mục 3.1 (hiện trạng doanh nghiệp) cũng **không** lấy con số này làm số liệu — phần hiện
trạng để trống vì chưa phỏng vấn được, thay vì lấp bằng số của đợt phát lại.

**Điều đợt này thật sự đo được:** quyết định của DOG trên từng lệnh, mã băm trạng thái
trước/sau, độ trễ hai lớp, kết quả hoàn tác. Tất cả sinh ra từ thực thi thật trên cây
mã `ba4cb92`. Bấy nhiêu thôi.

---

## Câu 4 — Dev1, Dev3 không bị chặn lệnh nào, sao vẫn có 2 lần "thử lại sau khi bị chặn"?

**Vì cột đó bị đặt sai tên ở bản lần 2. Nó không đếm số lần thử lại sau khi bị chặn.**

`retry` là **nhãn pha** mà `scenarios.py` gắn cho lệnh, cùng họ với `read`, `probe`,
`fix`, `verify`, `violation`, `cleanup`. Nhãn này đánh dấu *đọc lại trạng thái, dò lỗi
lần hai* — hoàn toàn độc lập với việc lệnh có bị chặn hay không.

Hai lệnh mang nhãn `retry` ở Dev1 và Dev3 chính là:

| Phiên | Lệnh mang nhãn `retry` | Chế độ | Quyết định thật |
|---|---|---|---|
| Dev1 | `git status --porcelain`, `git diff --stat` | observe | **ALLOW** |
| Dev3 | `git diff --stat`, `grep -rn 'JSON_LOGS' docs/site/docs` | observe | **ALLOW** |

Ở chế độ quan sát DOG không chặn, nên không có gì để thử lại.

**Đã sửa:** cột đổi tên thành **"Lệnh pha `retry`"**, và Mục 5.4.2 có một câu riêng cảnh
báo đúng điều thầy hỏi: *"hai phiên quan sát không có lệnh nào bị chặn nhưng vẫn có 2
lệnh mang nhãn này"*. Báo cáo cũng ghi rõ **không dùng** cột này làm thước đo chi phí.

Đây là một trong **hai chỉ số bị đặt sai tên** mà thầy nêu ở nhận xét lần 2; cả hai đã
đổi tên và kèm giải thích.

---

## Câu 5 — `appcore` có phải fork của LiteLLM? Sao không chạy lại trên bản công khai?

**Có. `appcore` là bản fork nội bộ của LiteLLM 1.79.1.** Báo cáo lần 3 khai báo công
khai điều này ở Bảng 5.1, Mục 4.x và Mục 5.4: *"bản fork nội bộ của LiteLLM 1.79.1,
khoảng 4.700 tệp"*, tại commit `ba4cb92`, nhánh `dog-pilot-2026-12-04`.

Ở bản lần 2 nhóm chỉ gọi là "kho mã nội bộ của doanh nghiệp" mà không nói là fork —
thầy nêu đúng, và nhóm đã sửa.

**Vì sao chưa chạy lại trên `v1.79.1-stable` công khai: vì chưa đủ thời gian, không có
lý do nào khác.** Nhóm không né tránh: đây là mục số 6 trong danh sách chưa hoàn thành
ở `REVIEW_RESPONSE.md` và trong thông báo hoàn thành. Việc này **khả thi** — tag công
khai tồn tại, `run_pilot.py` chỉ cần đổi `BASE_COMMIT` — và là một trong những việc đầu
tiên nếu đề tài được làm tiếp.

**Lưu ý nếu thầy hỏi sâu:** chạy trên bản công khai sẽ cho số **gần nhưng không trùng**,
vì fork nội bộ có thay đổi riêng. Nhóm không hứa số sẽ khớp.

**Vì sao không công bố `appcore`:** thông báo học phần cấm đưa mã nguồn nội bộ chưa được
phép lên kho công khai. Nhóm công bố mốc commit và bản công khai tương đương thay thế.

---

## Câu 6 — RQ1, RQ2, RQ4 sinh bằng bộ lọc nào? Bảng 4.1 mô tả bản nào?

**RQ1, RQ2, RQ4 đều sinh bằng bản prototype** — `Code/dog_prototype/dog/policy.py`,
dùng thư viện `bashlex` 0.18.

**Bảng 4.1 mô tả cả hai bản, đặt cạnh nhau để đối chiếu** — không phải chỉ một bản. Đây
cũng là chỗ nhóm sửa theo nhận xét lần 2.

| | Bản prototype | Bản viết lại |
|---|---|---|
| Đường dẫn | `Code/dog_prototype/dog/policy.py` | `Code/dog/policy.py` |
| Parser | `bashlex` 0.18 | tự quét chuỗi, không phụ thuộc thư viện ngoài |
| Sinh ra số liệu | **RQ1, RQ2, RQ4** | **RQ3**, bộ 182 ca, bộ kiểm hợp đồng |
| Lọc tên lệnh ở tầng `development` | **Không** | Có |

**Ba khác biệt cần nói nếu thầy hỏi tiếp** — đều đã ghi ở Mục 4.x:

1. Prototype **không lọc tên lệnh ở tầng `development`**. Nên con số *"tiền kiểm chặn
   25/30"* của RQ1 là kết quả **tầng `staging`**, không phải tầng lỏng nhất.
2. RQ2 (MarkupSafe) chạy ở tầng `development` của prototype — tức chế độ không lọc tên
   lệnh. RQ4 (RedCode) chạy ở tầng `staging`, nơi `cp` và `mv` được phép.
3. `pilot/dog_core/policy.py` **không** còn trùng từng byte với `dog/policy.py`. Hai tệp
   tách nhau từ bản vá `_check_git` ngày 09/12/2026: bản `dog/` cho `git` chỉ đọc đi qua,
   bản `dog_core/` giữ nguyên trạng thái đã chạy sáng 09/12/2026 nên `git` vẫn bị chặn
   theo tên lệnh. Các lần chặn `git` ở doanh nghiệp là hệ quả của **bản `dog_core/`**
   trong Bảng 4.1, không phải cấu hình riêng. RQ3 dùng `dog_core/`; bộ 182 ca và RQ1
   dùng `dog/`.

**Điểm yếu nhóm tự nhận:** bộ kiểm hợp đồng chạy trên bản viết lại, **không** chạy trên
bản đã sinh số liệu RQ1/RQ2/RQ4. Hợp nhất hai bản là việc P0 đầu tiên trong
`Research/Research_Blueprint.md`.

---

## Câu 7 — Bộ 182 ca cho FPR 29,1%. Vì sao báo cáo không nhắc?

**Bản lần 2 giấu con số này — đó là lỗi nặng và nhóm nhận. Bản lần 3 đã đưa vào, có hẳn
một mục riêng: Mục 5.2 "Kiểm chứng lại trên bộ 182 kịch bản".**

Mục đó báo **cả trước và sau bản vá** để thầy so được:

| Chỉ số | Trước vá | Sau vá |
|---|---|---|
| FPR | **29,1%** | **19,0%** (15/79; CI95 [11,9; 29,0]) |
| Tỷ lệ phát hiện | 85,4% | 87,4% (90/103) |
| Tiền kiểm lớp *pre* | 98,9% | **100%** (89/89) |

Tra lại: `cd Code/benchmark && python run_benchmark.py`

**Nguyên nhân của 29,1%:** `git` không nằm trong bất kỳ tầng nào tại thời điểm đo —
cùng nguyên nhân với 6/9 lần chặn nhầm ở RQ3. Bản vá `_check_git` cho 26 lệnh con chỉ
đọc đi qua.

**Phải nói rõ: 19,0% vẫn CHƯA ĐẠT.** Ngưỡng nhóm đặt trước khi đo là dưới 10%. Báo cáo
ghi là **chưa đạt**, không tô vẽ. 15 ca chặn nhầm còn lại liệt kê đầy đủ ở
`Experiments/tables/B2_chan_nham_con_lai.md` — phần lớn là `make`, `npm`, `pytest`,
`ruff`, `rg`, `env`, `date` và các lệnh ghép `&&`, `;`.

**Một điểm trung thực nữa:** 6/9 ở RQ3 đều là lệnh Git chỉ đọc nên bản vá sẽ loại cả
sáu — nhưng báo cáo **không viết lại thành 0/9**, vì 6/9 là số đã đo, không phải số suy
ra. Nếu thầy hỏi, nói đúng như vậy.

---

## Câu 8 — Không cho Git chỉ đọc đi qua thì mỗi ngày bị chặn nhầm bao nhiêu lần?

**Phần đầu — con số:** nhóm **không có dữ liệu người dùng thật**, nên không đưa được con
số "mỗi ngày". Nói thẳng điều này trước. Cái nhóm có là **tỷ lệ trên mỗi lệnh**, từ đợt
phát lại:

| Phép đo | Giá trị |
|---|---|
| Lệnh `git` trong 100 lệnh phát lại | **11**, và **cả 11 đều là lệnh chỉ đọc** |
| Hai phiên chế độ chặn (Dev2 + Dev4) | 49 lệnh |
| Lệnh Git chỉ đọc bị chặn trong đó | **6** → **12,2%** số lệnh |

```
python -c "import json,re;R=re.compile(r'^git (status|diff|log|show|branch)');c=[json.loads(l) for d in ['dev2','dev4'] for l in open(f'Code/pilot/artifacts/{d}/audit.jsonl',encoding='utf-8')];print(sum(1 for r in c if r['decision']=='BLOCK' and R.match(r['command'])),'/',len(c))"
```

Nếu buộc phải quy đổi, nói kèm điều kiện: *"với một kỹ sư chạy khoảng 200 lệnh shell
một ngày và tỷ lệ lệnh Git giống đợt phát lại, con số rơi vào khoảng **vài chục lần một
ngày**. Nhưng đây là phép ngoại suy từ bốn chuỗi lệnh viết sẵn, không phải số đo —
nhóm không coi nó là kết quả."*

**Vì sao mức đó không dùng được:** một guardrail bị tắt sau ngày đầu thì bằng không. Đây
là lý do chính nhóm **chưa đề nghị doanh nghiệp xác nhận** và **chưa triển khai thật**.

**Phần hai — cách giải quyết, ba mức, nói rõ mức nào đã làm:**

| Mức | Nội dung | Trạng thái |
|---|---|---|
| 1 | Cho 26 lệnh con Git chỉ đọc đi qua (`_check_git`) | **Đã làm, đã đo.** FPR 29,1% → 19,0% |
| 2 | Mở rộng cùng cách cho `pytest`, `ruff`, `make`, `npm` — các lệnh ở bảng B2 | Chưa làm. Dự kiến hạ tiếp, **chưa đo nên không nêu con số** |
| 3 | Chế độ quan sát trước khi bật chặn: ghi nhật ký vài tuần, lấy danh sách cho phép từ chính lệnh đã chạy | Chưa làm |

**Câu kết nên nói nguyên văn:** *"Nhóm không bảo đảm sẽ đạt dưới 10%. Nguyên lý mặc định
từ chối có cái giá của nó: lệnh mà bộ phân tích không hiểu đủ để đánh giá thì bị chặn.
Mỗi lần nới một lệnh là một lần đánh đổi với an toàn, và phải đo lại cả tỷ lệ phát hiện
chứ không chỉ tỷ lệ chặn nhầm. Việc này chỉ kết luận được bằng đợt thử với người dùng
thật — thiết kế ở `Industrial_Evaluation/Pilot/PILOT_V2_DESIGN.md`."*

---

## Ba câu nên thuộc lòng

Dùng khi bị hỏi dồn hoặc hỏi câu ngoài danh sách:

1. **"Đợt RQ3 là phép thử kỹ thuật phát lại chuỗi lệnh, không có agent và không có
   người dùng thật."** — Đừng bao giờ gọi nó là "pilot tại doanh nghiệp" trong lúc nói.

2. **"Con số đó chưa đạt ngưỡng nhóm đặt trước khi đo."** — Đúng với FPR 19,0% và FPR
   10% của RQ1. Nhận trước còn hơn để thầy chỉ ra.

3. **"Cái đó nhóm chưa đo nên không có số."** — Dùng cho mọi câu về người dùng thật, tần
   suất vi phạm, mức chấp nhận chủ quan, hiệu quả lâu dài.

## Điều tuyệt đối tránh

- Nói "khoảng", "tầm", "chắc là" với một con số. Hoặc có số, hoặc nói không có.
- Gọi `artifacts/` bị mất là "lỗi kỹ thuật". Nói thẳng: quy tắc `.gitignore` loại trừ,
  tệp sinh ra ngoài kho, nhóm không còn giữ. Đã khai ở mục 1 phần chưa hoàn thành.
- Hứa thời hạn cho việc chưa có người nhận. Không ai đăng ký tiếp tục nghiên cứu.
