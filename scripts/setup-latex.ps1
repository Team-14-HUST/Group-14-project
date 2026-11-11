# ==============================================================================
# Cài đặt tự động môi trường LaTeX trên Windows — Group 14 Project (SOICT)
# Chạy bằng lệnh:
#   powershell -ExecutionPolicy Bypass -File .\scripts\setup-latex.ps1
# ==============================================================================

$ErrorActionPreference = "Stop"

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  Cài đặt tự động môi trường LaTeX (Windows) — Group 14" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan

if (-not (Get-Command pdflatex -ErrorAction SilentlyContinue)) {
    if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
        Write-Error "Chưa tìm thấy winget. Vui lòng tải MiKTeX trực tiếp tại https://miktex.org/download"
    }
    Write-Host "==> Đang cài đặt MiKTeX qua winget..." -ForegroundColor Yellow
    winget install -e --id MiKTeX.MiKTeX --accept-package-agreements --accept-source-agreements
} else {
    Write-Host "==> Đã có sẵn pdflatex trên máy." -ForegroundColor Green
}

# Bật chế độ tự động tải các package còn thiếu khi biên dịch trên MiKTeX
if (Get-Command initexmf -ErrorAction SilentlyContinue) {
    Write-Host "==> Bật chế độ AutoInstall package tự động cho MiKTeX..." -ForegroundColor Yellow
    initexmf --set-config-value "[MPM]AutoInstall=1"
}

foreach ($cli in @("agy", "code", "cursor")) {
    if (Get-Command $cli -ErrorAction SilentlyContinue) {
        Write-Host "==> Cài đặt extension LaTeX Workshop cho $cli..." -ForegroundColor Yellow
        & $cli --install-extension James-Yu.latex-workshop | Out-Null
    }
}

Write-Host ""
Write-Host "[THÀNH CÔNG] Đã cấu hình xong! Mở lại terminal/IDE và mở tieu-luan-nhom-14-latex\DoAn.tex để Build." -ForegroundColor Green
