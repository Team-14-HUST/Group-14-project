# Tài liệu tham khảo — bản PDF

Tải ngày 14/12/2026. Mỗi tệp ứng với một mục trong
`references.bib` (bản đồng bộ của `Report/Tai_lieu_bo_sung/Tieu_luan_rut_gon/Danh_sach_tai_lieu_tham_khao.bib`).
Số thứ tự tệp **không** phải số trích dẫn trong tiểu luận.

| Tệp | Khóa bib | arXiv / nguồn |
|---|---|---|
| `01_alhasan2026_what-breaks-when-llms-code.pdf` | `alhasan2026breaks` | arXiv:2605.30777v3 — ASE 2026 |
| `02_wang2026_verigen-c.pdf` | `wang2026verigenc` | arXiv:2610.30725v1 |
| `03_wang2026_faithful-formal-specs.pdf` | `wang2026faithful` | arXiv:2610.32053v1 |
| `04_jimenez2024_swe-bench.pdf` | `jimenez2024swebench` | arXiv:2310.06770v3 — ICLR 2024 |
| `05_yang2024_swe-agent.pdf` | `yang2024sweagent` | arXiv:2405.15793v3 |
| `06_guo2024_redcode.pdf` | `guo2024redcode` | arXiv:2411.07781v1 — NeurIPS 2024 D&B |
| `07_wang2025_agentspec.pdf` | `wang2025agentspec` | arXiv:2503.18666v3 — ICSE 2026 |
| `08_shi2025_progent.pdf` | `shi2025progent` | arXiv:2504.11703v3 |
| `09_xiang2024_guardagent.pdf` | `xiang2024guardagent` | arXiv:2406.09187v3 — ICML 2025 |
| `10_chen2025_shieldagent.pdf` | `chen2025shieldagent` | arXiv:2503.22738v2 |
| `11_ruan2024_toolemu.pdf` | `ruan2024toolemu` | arXiv:2309.15817v2 — ICLR 2024 |
| `12_yuan2024_r-judge.pdf` | `yuan2024rjudge` | arXiv:2401.10019v3 — EMNLP Findings 2024 |
| `13_debenedetti2024_agentdojo.pdf` | `debenedetti2024agentdojo` | arXiv:2406.13352v3 — NeurIPS 2024 D&B |
| `14_goldberg1996_janus.pdf` | `goldberg1996janus` | USENIX Security 1996 |
| `15_provos2003_systrace.pdf` | `provos2003systrace` | USENIX Security 2003 |
| `16_moller2024_static-program-analysis.pdf` | `moller2024static` | Aarhus University, bản 15/10/2026 |

Siêu dữ liệu đầy đủ (tác giả, ngày công bố, ghi chú hội nghị) nằm trong
`_metadata.json`; nhật ký tải nằm trong `_download_log.json`.

## Hai lỗi thư mục đã phát hiện và sửa

Khi đối chiếu với siêu dữ liệu arXiv, hai mục trong `.bib` ghi sai:

1. **`shi2025progent`** — tiêu đề cũ ghi *"Progent: Programmable Privilege
   Control for LLM Agents"*. Tiêu đề thật là **"Progent: Securing AI Agents
   with Privilege Control"**. Mã arXiv (2504.11703) thì đúng.
2. **`xiang2024guardagent`** — xếp là `@misc` arXiv 2024, trong khi bài đã
   **được nhận vào ICML 2025**. Tương tự, `wang2025agentspec` đã được nhận
   vào **ICSE 2026**, không còn là bản tiền ấn phẩm.

Ngoài ra, bảy mục trước đây ghi tác giả là `and Others` nay đã điền đủ danh
sách tác giả, và năm mục được bổ sung mã arXiv để người đọc tra lại được.

## Không tải được

| Mục | Lý do |
|---|---|
| `thang2026giaotrinh` | Giáo trình Đại học Bách khoa Hà Nội, không phát hành trực tuyến |
| `nielson2010principles` | Sách Springer có bản quyền |
| Các mục là trang web | `github2026copilot`, `anthropic2026claude`, `anthropic2026hooks`, `openaiCodexConfig`, `minisweagentDocs`, `gvisor2024`, `register2025replit`, `nistMcNemar`, `itsdangerousIssue126`, `itsdangerousFix133` — là tài liệu trực tuyến, URL đã ghi trong `.bib` |

## Tệp đã có sẵn trong thư mục trước đó

`2411.07781v1.pdf`, `2605.30777v3.pdf`, `2610.30725v1.pdf`, `2610.32053v1.pdf`
trùng byte với các tệp 06, 01, 02, 03 ở trên (nhóm đã tải ngày 27/11); có thể
xóa để tránh lẫn. `best-practices-claude-code.pdf` và `research question.md`
giữ nguyên.
