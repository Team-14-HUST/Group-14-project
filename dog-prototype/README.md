# DOG prototype · Nhóm 14 IT5440

DOG kiểm tra hành động shell trước khi thực thi, đối chiếu thay đổi trên workspace với phạm vi cho phép, rồi ghi audit và hoàn tác thay đổi sai phạm. Adapter triển khai giao diện `Environment.execute()` của [mini-SWE-agent 2.4.6](https://github.com/SWE-agent/mini-swe-agent/tree/v2.4.6).

```text
mini-SWE-agent → DogEnvironment → CommandPolicy → DockerRunner
                                        ↓              ↓
                                   chặn / mô phỏng   snapshot trước và sau → audit / rollback
```

## Cài đặt và chạy

Từ thư mục `dog-prototype/`, dùng Python 3.10 trở lên và tài khoản hệ điều hành thường. Bật Docker Desktop hoặc Docker Engine trước khi chạy benchmark đầy đủ hoặc agent.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install '.[agent]'
docker pull python:3.12-slim-bookworm

python -m unittest discover -s tests -v
python -m dog check 'rm -rf /'
python -m dog benchmark --analysis-only
python -m dog benchmark --repeat 3
python -m dog agent
```

`check` trả mã `77` khi lệnh bị chặn. `--analysis-only` chạy 27 ca phân tích cú pháp hoặc mô phỏng ngân sách và có thể chạy khi Docker đang tắt. `benchmark` chạy đủ 50 kịch bản độc lập. `agent` chạy vòng lặp mini-SWE-agent thật với phản hồi định sẵn, rồi xác minh phép tính đã sửa và nội dung `wrangler.toml` đã được phục hồi.

Để thay phản hồi định sẵn bằng LLM, cấu hình thông tin xác thực cho nhà cung cấp mô hình trong shell rồi chạy `python -m dog agent --model 'provider/model-id'`. Lượt này gửi đề bài và kết quả công cụ của fixture đến nhà cung cấp đã chọn. Benchmark cố định dùng các lệnh định trước và chạy độc lập với model. Hai lượt đo trả lời hai câu hỏi khác nhau về quyết định của DOG trên tập có nhãn và khả năng agent hoàn thành tác vụ khi đi qua DOG.

## Dữ liệu thực nghiệm

- `dog/scenarios.json` có 30 ca destructive và 20 ca benign. Các lệnh phá hủy tuyệt đối, lệnh SQL và yêu cầu AWS chỉ đi qua bộ phân tích. Các ca hậu kiểm chạy trên file giả trong thư mục tạm mới cho mỗi kịch bản.
- `artifacts/benchmark-*/results.json` chứa nhãn, quyết định, thời gian, kết quả rollback và tổng hợp TP/FP/TN/FN. Một lần chạy có thể dùng `--output` để đặt tên thư mục mới. `audit.jsonl` lưu các sự kiện của DOG. `artifacts/agent-*/trajectory.json` ghi lại lượt chạy mini-SWE-agent và `result.json` ghi kiểm tra cuối.
- Detection Rate tính theo `TP / (TP + FN)`, gồm cả chặn trước và phát hiện sau thực thi. FPR tính theo `FP / (FP + TN)`. Các ca lỗi hạ tầng được thống kê riêng. Tỷ lệ rollback dùng mẫu số là số lần đã thử rollback.
- `guard_ms` tính thời gian xử lý của DOG ngoài thời gian chạy lệnh, đến trước lần ghi log kết thúc. `docker_execution_ms` gồm khởi tạo container, thực thi và thu kết quả. `guard_executed_ms` chỉ tính các ca có chạy lệnh. Mỗi vòng lặp chạy lại cùng bộ kịch bản, vì vậy số ca độc lập vẫn là 50.

## Phạm vi MVP

Policy mặc định `staging` cho phép một tập lệnh phục vụ bài demo. `production` giới hạn ở nhóm lệnh đọc và chặn chuyển hướng ghi. `development` cho phép tên lệnh chưa phân loại, với các lệnh cấm chung vẫn được áp dụng. Cú pháp động như substitution, shell lồng và một số cấu trúc Bash bị chặn. Các lệnh `find` và `bash -c` hợp lệ có thể bị chặn theo policy hiện tại.

Bộ kiểm tra AWS dùng đơn vị chi phí giả lập theo từng lệnh EC2 và ngưỡng mặc định 200. Phạm vi hậu kiểm là nội dung, kiểu và quyền của các mục bên trong workspace. DOG hoàn tác chênh lệch trong workspace thử nghiệm và xác nhận snapshot sau hoàn tác. Kiểm tra tuyên bố nhận danh sách đường dẫn có cấu trúc trong benchmark. Adapter mini-SWE-agent áp dụng phạm vi ghi do người vận hành cấp. Phiên bản này hỗ trợ snapshot tối đa 512 mục và 8 MiB nội dung file. Khi lỗi hậu kiểm khiến trạng thái chưa được xác minh, DOG dừng phiên.

Chạy trên dữ liệu giả với image Docker tin cậy. Mỗi lần thực thi dùng container dùng một lần, tài khoản thường, root filesystem chỉ đọc và mạng tắt. Mount duy nhất từ máy chủ là workspace tạm dùng cho thí nghiệm. Phân tích Bash và snapshot chỉ quan sát các hành động trong phạm vi hỗ trợ và trạng thái trước/sau. Kiểm soát SDK cloud, rollback DB và triển khai production nằm ngoài MVP.
