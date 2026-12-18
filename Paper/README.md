# Paper — Bản thảo bài báo khoa học tiếng Anh (arXiv-ready)

Nhóm 14 · Đề tài 7TT · IT5440 · Cập nhật 19/12/2026

| Mục | Nội dung |
|---|---|
| **Tiêu đề** | *Destructive Operations Guardrail: Two-Phase Runtime Enforcement with State-Based Evidence and Rollback for Coding Agents* |
| **Bản PDF** | [`Manuscript.pdf`](Manuscript.pdf) — **12 trang** |
| **Mã nguồn LaTeX** | [`LaTeX/main.tex`](LaTeX/main.tex), [`LaTeX/references.bib`](LaTeX/references.bib) |
| **Biên dịch** | `cd LaTeX && latexmk -pdf main.tex` — chỉ cần `article` chuẩn, **biên dịch được trên Overleaf** |
| **Tác giả** | **7 thành viên có đóng góp.** Theo nhận xét lần 2 của giảng viên, thành viên không đóng góp **không** đứng tên bản này |

> ⚠ **Nhóm chưa gửi bài tới arXiv, hội nghị hay tạp chí nào**, và sẽ không gửi trước khi
> giảng viên rà soát và thống nhất nội dung khoa học, danh sách tác giả, phạm vi sử dụng
> dữ liệu doanh nghiệp và phương án công bố — theo đúng Mục 2 của thông báo.

## Mười một thành phần theo yêu cầu

| # | Thành phần | Mục trong bài |
|---|---|---|
| 1 | Title, Authors, Affiliations | trang bìa |
| 2 | Abstract and Keywords | trước §1 |
| 3 | Introduction, Research Questions and Contributions | §1 |
| 4 | Background and Related Work | §2 |
| 5 | Proposed Method and System Architecture | §3 |
| 6 | Experimental Design | §4 |
| 7 | Results and Discussion | §5 |
| 8 | **Industrial Evaluation** | §6 |
| 9 | Threats to Validity and Limitations | §7 |
| 10 | Conclusion and Future Work | §8 |
| 11 | References | cuối bài |

Kèm theo: *Data and Code Availability*, *Acknowledgements*, *Use of AI Tools*.

## Phân biệt nội dung kế thừa và nội dung nhóm đề xuất

| Kế thừa từ công trình đã công bố | Nhóm đề xuất, xây dựng và kiểm chứng |
|---|---|
| Số liệu sự cố: 16.586 issue → 547 sự cố, 134 ca Destructive Operations (`alhasan2026breaks`) | **Đặc tả tập vi phạm `V`** hợp nhất phạm vi người vận hành và khai báo agent (C1) |
| Nhận định đặc tả hình thức có thể đi theo hành vi sai (`wang2026faithful`) | **Kiến trúc hai lớp** tiền kiểm + hậu kiểm kèm hoàn tác (C2) |
| Bộ chấm RedCode-Exec và bộ chấm của chính tác giả (`guo2024redcode`) | **Giao thức đánh giá ghép cặp** tách guardrail khỏi hành vi tự từ chối của mô hình (C3) |
| Nền tảng cách ly tiến trình: Janus, Systrace, gVisor | **Lớp bằng chứng dựa trên Git** giữ chi phí hằng số trên kho mã lớn; **bộ 182 kịch bản** và bản vá mức đối số (C4) |

Bài báo nêu rõ ở §2 rằng phần so sánh với công trình liên quan là **so đặc điểm thiết
kế**, không phải so số đo trên cùng bộ dữ liệu, nên **không có phát biểu nào về việc DOG
tốt hơn** AgentSpec hay Progent.

## Quan hệ với báo cáo tiếng Việt

Bài báo này **không có số liệu mới**: mọi con số lấy từ báo cáo tiếng Việt
([`../Report/Bao_cao_tieu_luan.pdf`](../Report/Bao_cao_tieu_luan.pdf)) và từ các tệp
`results_v2.json`, `metrics.json` đã commit. Báo cáo 50 trang là bản đầy đủ; bài báo là
bản nén 12 trang theo 11 mục trên.

## Supplementary

[`Supplementary/`](Supplementary/) — xem `README.md` trong đó.
