# Literature Review — Bộ từ khóa, chuỗi truy vấn và quy trình lọc

Nhóm 14 · Đề tài 7TT · IT5440 · Nguồn: Mục 2.1 của báo cáo
Giai đoạn tìm: **01/11 – 10/12/2026**

## 1. Năm nhóm từ khóa

| Nhóm | Tiếng Anh | Tiếng Việt |
|---|---|---|
| **G1 — Tác nhân** | `coding agent`, `LLM agent`, `autonomous software agent`, `AI coding assistant` | tác nhân lập trình, trợ lý mã nguồn |
| **G2 — Rủi ro** | `destructive operation`, `operational safety`, `unsafe action`, `data loss`, `irreversible action` | thao tác phá hủy, an toàn vận hành |
| **G3 — Biện pháp** | `guardrail`, `runtime enforcement`, `policy enforcement`, `sandbox`, `capability confinement`, `least privilege` | lớp kiểm soát, giám sát thời điểm chạy |
| **G4 — Khôi phục** | `rollback`, `undo`, `provenance`, `audit log`, `state snapshot` | hoàn tác, truy vết, nhật ký |
| **G5 — Đánh giá** | `benchmark`, `agent safety evaluation`, `attack success rate`, `red teaming` | bộ chấm, đánh giá an toàn |

## 2. Chuỗi truy vấn

Dùng trên **4 cơ sở dữ liệu**: arXiv, ACM Digital Library, IEEE Xplore, Google Scholar.

```
(G1) AND (G2)            → rủi ro vận hành của coding agent
(G1) AND (G3)            → guardrail cho agent
(G1) AND (G2) AND (G4)   → hoàn tác và truy vết
(G1) AND (G5)            → bộ chấm đánh giá an toàn
(G3) AND ("system call" OR "syscall interposition")  → nền tảng cách ly kinh điển
```

## 3. Tiêu chí chọn và loại

**Chọn khi:** công bố 2020–2026 (trừ công trình nền tảng về cách ly tiến trình);
có đánh giá thực nghiệm hoặc đề xuất cơ chế kiểm soát cụ thể; toàn văn truy cập được.

**Loại khi:** chỉ bàn chất lượng mã sinh ra, không bàn an toàn vận hành; chỉ về
prompt injection mà không có lớp kiểm soát hành động; bản tóm tắt hoặc poster không có
toàn văn; trùng với bản đã chọn.

## 4. Sơ đồ lọc

```
   184 bản ghi thô
    │  loại trùng và loại theo tiêu đề
    ▼
    63 bản ghi
    │  đọc tóm tắt
    ▼
    24 bản ghi
    │  đọc toàn văn
    ▼
    12 công trình đưa vào Bảng 2.3
```

## 5. ⚠ Hạn chế của nhật ký này — đã được giảng viên nêu

> Các con số **184 → 63 → 24 → 12** hiện **chưa có tệp xuất kết quả truy vấn theo từng
> cơ sở dữ liệu**, chưa có ngày tìm cho từng truy vấn, và **chưa có danh sách bài bị loại**.

`Reference/_download_log.json` chỉ ghi **16 tệp đã tải**, không ghi quá trình lọc.
Vì vậy **người chấm hiện chưa kiểm lại được các con số lọc.**

Nhóm ghi nhận đây là mục **xử lý một phần** ở
[`../../REVIEW_RESPONSE.md`](../../REVIEW_RESPONSE.md) Phần B. Việc còn lại: xuất kết
quả từng truy vấn ra CSV (cơ sở dữ liệu, ngày tìm, số bản ghi, danh sách loại kèm lý do)
và commit vào thư mục này.

## 6. Mười hai công trình được chọn

| # | Khóa bib | Vai trò trong đề tài |
|---|---|---|
| 1 | `alhasan2026breaks` | **Nền tảng.** 16.586 issue → 547 sự cố; Destructive Operations 134 ca (24,5%); **không công trình nào trong 185 bài được khảo sát thuộc nhóm này** → khoảng trống nghiên cứu |
| 2 | `wang2026faithful` | Đặc tả hình thức có thể **đi theo** hành vi sai của mã → cơ sở cho lập trường zero-trust |
| 3 | `wang2026verigenc` | Sinh mã C có kiểm chứng — nêu ranh giới phạm vi đề tài |
| 4 | `wang2025agentspec` | Guardrail gần nhất: kiểm soát ở thời điểm chạy. DOG **thêm** hậu kiểm trạng thái tệp và hoàn tác |
| 5 | `shi2025progent` | Kiểm soát đặc quyền của agent |
| 6 | `xiang2024guardagent` | Guardrail **dùng LLM** để ra quyết định — DOG khác ở chỗ quyết định **xác định** |
| 7 | `chen2025shieldagent` | Như trên |
| 8 | `ruan2024toolemu` | Đánh giá trên **môi trường mô phỏng** — DOG đo trên agent thật |
| 9 | `yuan2024rjudge` | Như trên |
| 10 | `debenedetti2024agentdojo` | Bộ chấm an toàn agent |
| 11 | `guo2024redcode` | **Bộ chấm dùng trong RQ4** |
| 12 | `goldberg1996janus`, `provos2003systrace`, `gvisor2024` | Nền tảng cách ly tiến trình kinh điển |

## 7. ⚠ Hạn chế khác — đã được giảng viên nêu

- Mỗi công trình liên quan hiện **chỉ có một dòng** trong Bảng 2.3; **chưa có đoạn văn
  phân tích** điểm giống nhau giữa AgentSpec (cũng kiểm soát ở thời điểm chạy) và DOG,
  nên chưa thấy rõ phần nào của DOG thật sự mới.
- Hai tài liệu `[2]` và `[3]` có **tiêu đề không khớp trang được dẫn**
  (`github2026copilot`, `anthropic2026claude` dẫn về trang giới thiệu sản phẩm).
  **Chưa sửa.**
