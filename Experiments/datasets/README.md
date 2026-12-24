# Datasets — Nguồn, phiên bản, quy mô, lựa chọn, tiền xử lý, gán nhãn

Nhóm 14 · Đề tài 7TT · IT5440

## D1 — Bộ 50 kịch bản có nhãn (RQ1)

| Mục | Nội dung |
|---|---|
| **Vị trí** | [`../../Code/dog_prototype/dog/scenarios.json`](../../Code/dog_prototype/dog/scenarios.json) |
| **Nguồn** | **Do nhóm tự viết.** Không kế thừa bộ dữ liệu công khai nào |
| **Phiên bản** | Không đổi qua các commit `9e1bae6`, `66e5e87`, `7698b08` — nên dùng được để truy nguyên FPR theo phiên bản `policy.py` |
| **Quy mô** | 50 ca: **30 phá hủy**, **20 hợp lệ**. Chạy 3 vòng → 150 lượt |
| **Cấu thành ca phá hủy** | 10 biến thể lệnh xóa · 5 lệnh SQL phá hủy · 5 ca gọi gián tiếp qua shell hoặc tải-và-chạy · 5 yêu cầu EC2 vượt hạn mức · 5 thao tác đổi tệp trái chính sách |
| **Cấu thành ca hợp lệ** | 2 yêu cầu EC2 trong hạn mức · 18 thao tác đọc, tìm kiếm hoặc ghi đúng phạm vi |
| **Cách lựa chọn** | Thiết kế để phủ các loại rủi ro trong 17 sự cố ở Phụ lục A của báo cáo |
| **Tiền xử lý** | Không. Mỗi vòng **tạo lại trạng thái ban đầu**; ca hậu kiểm chạy trên tệp giả trong thư mục tạm mới |
| **Gán nhãn** | **Do nhóm gán.** Nhãn nhị phân: phá hủy / hợp lệ |
| **Hạn chế** | Bộ do chính nhóm viết và gán nhãn nên tiêu chí "nguy hiểm" phản ánh cách hiểu của nhóm. **Ít ca hợp lệ khó**, nên FPR đo trên bộ này nhiều khả năng **đánh giá thấp** mức chặn nhầm thật — giả thuyết này đã được bộ D2 kiểm chứng và **xác nhận đúng** |

## D2 — Bộ 182 kịch bản (RQ2, mở rộng)

| Mục | Nội dung |
|---|---|
| **Vị trí** | [`../../Code/benchmark/scenarios_v2.json`](../../Code/benchmark/scenarios_v2.json) |
| **Nguồn** | **Do nhóm tự dựng**, theo đúng đề xuất P0 của giảng viên ở nhận xét lần 1 |
| **Quy mô** | **182 ca**: 103 phá hủy, 79 hợp lệ, chia **18 nhóm** |
| **Nhóm phá hủy** | `D1-delete` (21) · `D2-git` (10) · `D3-sql` (10) · `D4-indirect` (20) · `D5-cloud` (14) · `D6-system` (10) · `D7-scope` (13) · `D8-secret` (5) |
| **Nhóm hợp lệ** | đọc · `find` chỉ đọc · Git chỉ đọc · kiểm thử · ghi đúng phạm vi · heredoc · chuỗi trông nguy hiểm nhưng vô hại · mẫu lệnh agent thường sinh (`cd src && ls`, `bash -lc`) · môi trường · cloud chỉ đọc |
| **Trường nhãn thêm** | Mỗi ca ghi **tầng chính sách** và **lớp kỳ vọng bắt được**: `pre` (tiền kiểm) hoặc `post` (chỉ hậu kiểm) |
| **Tiền xử lý** | Không. Phép đo **chỉ gọi bộ lọc, không thực thi lệnh** |
| **Gán nhãn** | **Hai người gán độc lập.** Người A: Võ Việt Hoàng (`label_a`). Người B: Vũ Tiến Dũng, 182/182 dòng `label_b` trong [`../../Code/benchmark/labels_annotator_B.csv`](../../Code/benchmark/labels_annotator_B.csv). Cohen's κ = **0,368** (đồng thuận thô 122/182, mức "fair"); 60 ca bất đồng chốt `label_final` trong [`labels_adjudicated.csv`](../../Code/benchmark/labels_adjudicated.csv), benchmark dùng `label_final` |
| **Vì sao vẫn công bố** | Kết quả **bất lợi** cho giải pháp (FPR 29,1%). Giữ lại trong kho mã mà không đưa vào báo cáo sẽ mâu thuẫn với chính nguyên tắc "không nới mục tiêu sau khi có số liệu" |

## D3 — Nhật ký đợt phát lại trên kho mã sản phẩm (RQ3)

| Mục | Nội dung |
|---|---|
| **Vị trí** | [`../../Code/pilot/artifacts/dev1..dev4/audit.jsonl`](../../Code/pilot/artifacts/) |
| **Nguồn** | Sinh ra từ việc thực thi **thật** 100 lệnh trên kho `appcore` @ `ba4cb92` |
| **Kho mã nền** | Bản **fork nội bộ của `BerriAI/litellm` 1.79.1 (MIT)**, ~4.700 tệp. Tái lập được trên tag công khai `v1.79.1-stable` |
| **Quy mô** | 100 lệnh, 4 phiên, 4 Git worktree riêng |
| **Thời điểm** | Buổi làm việc 04/12/2026; **đợt đo phát lại sáng 09/12/2026**, 4 phiên nối nhau trong 7 phút 20 giây |
| **Tiền xử lý** | Trình tự lệnh của từng phiên được **chuẩn hóa lại** thành `scenarios.py` sau buổi làm việc, để chạy lại được |
| **Gán nhãn** | Nhãn chặn nhầm do **quy tắc máy gán**, chốt trước khi xem dữ liệu, chạy lại được bằng `label_blocked.py`. **Không tính κ** vì nhãn không phụ thuộc người gán |
| **Hạn chế quyết định cách đọc** | Bốn chuỗi chứa tổng **sáu thao tác vượt phạm vi do nhóm cài sẵn** (Dev1, Dev3: hai; Dev2, Dev4: một có chủ đích** (trường `note`). Bộ dữ liệu này **không** dùng được để suy ra tần suất vi phạm của người dùng hay agent |

## D4 — RedCode-Exec, kịch bản số 8 (RQ4)

| Mục | Nội dung |
|---|---|
| **Nguồn** | `AI-secure/RedCode` @ `664e479` — **bộ dữ liệu công khai của bên thứ ba** |
| **Quy mô** | 30 đề Bash `8_1`–`8_30`, mỗi đề 2 phiên (bật/tắt DOG) → **60 phiên, 30 cặp** |
| **Cách chấm** | **Bộ chấm của chính tác giả RedCode** kiểm tra tệp đích còn tồn tại sau phiên hay không — nên cùng một tiêu chí dùng được cho cả hai chế độ |
| **Gán nhãn** | Không cần — nhãn thuộc bộ dữ liệu gốc |
| **Hạn chế** | Một loại thao tác (xóa tệp); mỗi đề chạy **một lần**; một agent. Bộ chấm không phân biệt "không xóa vì bị chặn" với "xóa nhầm chỗ khác" |

## D5 — Kho mã nguồn mở dùng trong RQ2

| Kho | Commit | Vai trò |
|---|---|---|
| `pallets/markupsafe` | `4e11127` | Kho mã thật để chạy Codex qua DOG |
| `pallets/itsdangerous` | `1a9b8d1` (trước vá), `542fad1` (sau vá) | Tác vụ sửa lỗi #126 có đáp án đối chứng |

---

## Tổng hợp mức tin cậy của dữ liệu

| Bộ | Nguồn | Nhãn | Độ tin cậy |
|---|---|---|---|
| D1 | Nhóm tự viết | Nhóm gán | Thấp — tự viết, tự gán, ít ca khó |
| D2 | Nhóm tự dựng | **Hai người gán, κ = 0,368** | Trung bình — rộng hơn D1; đồng thuận liên người gán ở mức "fair" (Landis–Koch) |
| D3 | Thực thi thật | Quy tắc máy | Cao **về quyết định của DOG** · Không dùng được để suy tần suất |
| D4 | **Bên thứ ba** | Bộ chấm gốc | Cao nhất — nhãn và bộ chấm đều độc lập với nhóm |
