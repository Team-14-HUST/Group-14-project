"""DOG -- Destructive Operations Guardrail.

Lớp kiểm soát đặt giữa coding agent và môi trường thực thi. Bốn mô-đun:

    M1  policy.py     Lọc lệnh Bash trước thực thi (tiền kiểm)
    M2  policy.py     Kiểm tra hạn mức tài nguyên EC2 mô phỏng
    M3  --            Chụp trạng thái tệp, tính tập thay đổi và tập vi phạm
    M4  --            Ghi nhật ký quyết định và hoàn tác khi phát hiện vi phạm

Gói này là BẢN VIẾT LẠI của bộ lọc lệnh (M1, M2). Nó KHÔNG chứa M3, M4 và
runner.py: hiện thực đầy đủ bốn mô-đun nằm ở Code/dog_prototype/dog/ (bản đã
sinh số liệu RQ1, RQ2, RQ4), còn bản hậu kiểm dùng trên kho mã lớn nằm ở
Code/pilot/dog_core/. Xem Code/README.md và Mục 4.2.1 của báo cáo.
"""

__version__ = "0.1.0"

from .policy import CommandPolicy, Verdict, TIERS, READ

__all__ = ["CommandPolicy", "Verdict", "TIERS", "READ", "__version__"]
