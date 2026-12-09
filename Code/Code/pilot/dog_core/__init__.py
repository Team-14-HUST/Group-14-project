"""DOG core: hai lớp tiền kiểm (policy) + hậu kiểm (evidence/rollback).

Bản này bù các mô-đun mà nhận xét của giảng viên nêu là thiếu trong repo
(guard.py, evidence.py, runner.py) và tái sử dụng nguyên văn policy.py của
prototype Code/dog/policy.py để bảo đảm mô tả báo cáo khớp mã.
"""

from .guard import Guard
from .policy import CommandPolicy, Verdict

__all__ = ["Guard", "CommandPolicy", "Verdict"]
