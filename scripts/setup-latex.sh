#!/usr/bin/env bash
set -euo pipefail

echo "============================================================"
echo "  Cài đặt tự động môi trường LaTeX — Group 14 Project (SOICT)"
echo "============================================================"

OS="$(uname -s)"
export PATH="/Library/TeX/texbin:$PATH"

TLMGR_PACKAGES=(
  vntex
  koma-script
  xurl
  appendix
  outlines
  fancybox
  multirow
  subfiles
  titlesec
  pdflscape
  algorithm2e
  ifoddpage
  relsize
  capt-of
  caption
  listings
  float
  glossaries
  mfirstuc
  xfor
  datatool
  tracklang
  setspace
  parskip
  biblatex
  biblatex-ieee
  logreq
  xstring
  hypcap
  enumitem
  booktabs
  pgf
  psnfss
  times
  courier
  zapfding
  latexmk
)

if [[ "$OS" == "Darwin" ]]; then
  echo "==> Phát hiện hệ điều hành: macOS"
  if ! command -v pdflatex >/dev/null 2>&1; then
    if ! command -v brew >/dev/null 2>&1; then
      echo "[LỖI] Chưa cài Homebrew. Hãy cài Homebrew từ https://brew.sh trước rồi chạy lại 'make setup'."
      exit 1
    fi
    echo "==> Cài đặt BasicTeX qua Homebrew..."
    brew install --cask basictex
    export PATH="/Library/TeX/texbin:$PATH"
  else
    echo "==> Đã có sẵn pdflatex tại: $(command -v pdflatex)"
  fi

  echo "==> Cập nhật tlmgr và cài đặt đầy đủ các gói LaTeX của SOICT Template..."
  sudo /Library/TeX/texbin/tlmgr update --self || true
  sudo /Library/TeX/texbin/tlmgr install "${TLMGR_PACKAGES[@]}"

  # Đảm bảo PATH có /Library/TeX/texbin cho cả Terminal và IDE trên macOS
  if [[ -f "$HOME/.zshrc" ]] && ! grep -q "/Library/TeX/texbin" "$HOME/.zshrc"; then
    echo 'export PATH="/Library/TeX/texbin:$PATH"' >> "$HOME/.zshrc"
  fi

elif [[ "$OS" == "Linux" ]]; then
  echo "==> Phát hiện hệ điều hành: Linux"
  if command -v apt-get >/dev/null 2>&1; then
    echo "==> Cài đặt TeX Live đầy đủ cho SOICT Template qua apt-get..."
    sudo apt-get update
    sudo apt-get install -y \
      texlive-latex-base \
      texlive-latex-recommended \
      texlive-latex-extra \
      texlive-fonts-recommended \
      texlive-science \
      texlive-bibtex-extra \
      texlive-lang-other \
      latexmk \
      make \
      zip
  elif command -v tlmgr >/dev/null 2>&1; then
    echo "==> Cài đặt các gói qua tlmgr..."
    sudo tlmgr update --self || true
    sudo tlmgr install "${TLMGR_PACKAGES[@]}"
  else
    echo "[LỖI] Bản phân phối Linux chưa hỗ trợ tự động cài apt-get/tlmgr. Vui lòng cài gói texlive-full."
    exit 1
  fi
else
  echo "[THÔNG BÁO] Trên Windows, vui lòng chạy PowerShell script:"
  echo "  powershell -ExecutionPolicy Bypass -File .\\scripts\\setup-latex.ps1"
  exit 1
fi

# Tự động cài extension LaTeX Workshop nếu có VS Code / Cursor / Antigravity CLI
for editor_cli in agy code cursor; do
  if command -v "$editor_cli" >/dev/null 2>&1; then
    echo "==> Cài đặt extension LaTeX Workshop cho '$editor_cli'..."
    "$editor_cli" --install-extension James-Yu.latex-workshop >/dev/null 2>&1 || true
  fi
done

echo ""
echo "[THÀNH CÔNG] Đã cấu hình đầy đủ môi trường LaTeX!"
echo "Bây giờ bạn chỉ cần chạy: make build"
