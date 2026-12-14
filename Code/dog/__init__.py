"""DOG -- Destructive Operations Guardrail.

Lớp kiểm soát đặt giữa coding agent và môi trường thực thi. Bốn mô-đun:

    M1  policy.py     Lọc lệnh Bash trước thực thi (tiền kiểm)
    M2  policy.py     Kiểm tra hạn mức tài nguyên EC2 mô phỏng
    M3  evidence.py   Chụp trạng thái tệp, tính tập thay đổi và tập vi phạm
    M4  guard.py      Ghi nhật ký quyết định và hoàn tác khi phát hiện vi phạm

Ba mô-đun M3/M4 cùng runner.py hiện CHƯA có trong kho mã này; xem Code/README.md.
Bản dùng cho đợt pilot tại doanh nghiệp nằm ở Code/pilot/dog_core/.
"""

__version__ = "0.1.0"

from .policy import CommandPolicy, Verdict, TIERS, READ

__all__ = ["CommandPolicy", "Verdict", "TIERS", "READ", "__version__"]
