# ==============================================================================
# Group 14 Project — IT5440 LaTeX Automation Makefile
# Hỗ trợ: macOS (BasicTeX/MacTeX), Ubuntu/Debian/WSL (TeX Live), Docker
# ==============================================================================

LATEX_DIR := tieu-luan-nhom-14-latex
MAIN      := DoAn
ZIP_OUT   := tieu-luan-nhom-14-overleaf.zip
REPO      ?= https://doanduccuong@github.com/doanduccuong/Group-14-project.git

# Tự động nối thêm /Library/TeX/texbin trên macOS nếu chưa có trong PATH
export PATH := /Library/TeX/texbin:$(PATH)

PDFLATEX  := pdflatex -interaction=nonstopmode -halt-on-error
BIBTEX    := bibtex

REQUIRED_STYS := vietnam.sty scrextend.sty subfiles.sty titletoc.sty \
                 glossaries.sty glossary-superragged.sty biblatex.sty \
                 ieee.bbx algorithm2e.sty appendix.sty xurl.sty hypcap.sty

.PHONY: help setup check build clean zip docker-build push

all: build

help:
	@echo "Các lệnh hỗ trợ cho Group 14 Project:"
	@echo "  make setup         - Tự động cài đặt đầy đủ LaTeX & các gói chuẩn SOICT (macOS / Linux / WSL)"
	@echo "  make check         - Kiểm tra môi trường và toàn bộ gói LaTeX cần thiết"
	@echo "  make build         - Biên dịch báo cáo ra $(LATEX_DIR)/$(MAIN).pdf (mặc định khi gõ 'make')"
	@echo "  make clean         - Xoá toàn bộ file tạm (.aux, .bbl, .log, .toc, .out...)"
	@echo "  make zip           - Đóng gói file sạch $(ZIP_OUT) để upload lên Overleaf"
	@echo "  make docker-build  - Biên dịch PDF bằng Docker (không cần cài LaTeX lên máy)"
	@echo "  make push REPO=... - Commit toàn bộ thay đổi mới nhất và đẩy lên GitHub repo chỉ định"

setup:
	@bash scripts/setup-latex.sh

check:
	@echo "==> Kiểm tra trình biên dịch pdflatex & bibtex..."
	@command -v pdflatex >/dev/null 2>&1 || { echo "[LỖI] Chưa tìm thấy pdflatex. Hãy chạy: make setup"; exit 1; }
	@command -v bibtex >/dev/null 2>&1 || { echo "[LỖI] Chưa tìm thấy bibtex. Hãy chạy: make setup"; exit 1; }
	@echo "==> Kiểm tra các gói LaTeX của SOICT Template..."
	@missing=0; \
	for pkg in $(REQUIRED_STYS); do \
		if ! kpsewhich "$$pkg" >/dev/null 2>&1; then \
			echo "  [THIẾU] $$pkg"; \
			missing=1; \
		fi; \
	done; \
	if [ "$$missing" -eq 1 ]; then \
		echo "[LỖI] Thiếu gói LaTeX. Hãy chạy: make setup"; \
		exit 1; \
	fi
	@echo "[OK] Môi trường LaTeX đã đầy đủ 100% sẵn sàng biên dịch!"

build: check
	@echo "==> Đang biên dịch $(LATEX_DIR)/$(MAIN).tex ..."
	cd "$(LATEX_DIR)" && $(PDFLATEX) $(MAIN).tex >/dev/null
	cd "$(LATEX_DIR)" && $(BIBTEX) $(MAIN) >/dev/null
	cd "$(LATEX_DIR)" && $(PDFLATEX) $(MAIN).tex >/dev/null
	cd "$(LATEX_DIR)" && $(PDFLATEX) $(MAIN).tex >/dev/null
	@echo "[HOÀN TẤT] Đã xuất PDF tại: $(LATEX_DIR)/$(MAIN).pdf"

clean:
	@echo "==> Đang dọn file tạm trong $(LATEX_DIR)/ ..."
	rm -f "$(LATEX_DIR)"/*.aux "$(LATEX_DIR)"/*.bbl "$(LATEX_DIR)"/*.bcf \
	      "$(LATEX_DIR)"/*.blg "$(LATEX_DIR)"/*-blx.bib "$(LATEX_DIR)"/*.fdb_latexmk \
	      "$(LATEX_DIR)"/*.fls "$(LATEX_DIR)"/*.lof "$(LATEX_DIR)"/*.log \
	      "$(LATEX_DIR)"/*.lot "$(LATEX_DIR)"/*.out "$(LATEX_DIR)"/*.run.xml \
	      "$(LATEX_DIR)"/*.synctex* "$(LATEX_DIR)"/*.toc \
	      "$(LATEX_DIR)"/Chuong/*.aux "$(LATEX_DIR)"/Chuong/*.bbl \
	      "$(LATEX_DIR)"/Chuong/*.blg "$(LATEX_DIR)"/Chuong/*-blx.bib \
	      "$(LATEX_DIR)"/Chuong/*.fdb_latexmk "$(LATEX_DIR)"/Chuong/*.fls \
	      "$(LATEX_DIR)"/Chuong/*.log "$(LATEX_DIR)"/Chuong/*.out \
	      "$(LATEX_DIR)"/Chuong/*.pdf "$(LATEX_DIR)"/Chuong/*.run.xml \
	      "$(LATEX_DIR)"/Chuong/*.synctex*
	@echo "[OK] Đã dọn sạch file tạm."

zip: clean
	@echo "==> Đóng gói $(ZIP_OUT) cho Overleaf..."
	rm -f "$(ZIP_OUT)"
	cd "$(LATEX_DIR)" && zip -r "../$(ZIP_OUT)" \
		DoAn.tex Bia.tex Bia_lot.tex Tu_viet_tat.tex \
		Danh_sach_tai_lieu_tham_khao.bib README.md \
		Chuong/*.tex Hinh_ve/* -x "*.DS_Store"
	@echo "[OK] Đã tạo gói Overleaf: $(ZIP_OUT)"

docker-build:
	@command -v docker >/dev/null 2>&1 || { echo "[LỖI] Chưa cài Docker."; exit 1; }
	docker run --rm -v "$(CURDIR)/$(LATEX_DIR):/workdir" -w /workdir texlive/texlive:latest \
		sh -c "pdflatex -interaction=nonstopmode DoAn.tex && bibtex DoAn && pdflatex -interaction=nonstopmode DoAn.tex && pdflatex -interaction=nonstopmode DoAn.tex"
	@echo "[HOÀN TẤT] Đã xuất PDF qua Docker tại: $(LATEX_DIR)/$(MAIN).pdf"

push:
	git config user.name "doanduccuong"
	git config user.email "cuong12c12000@gmail.com"
	git config commit.gpgsign false
	git add -A
	git diff --cached --quiet || git commit -m "Add LaTeX setup automation (Makefile, scripts, VS Code config)"
	git remote set-url origin "$(REPO)" 2>/dev/null || git remote add origin "$(REPO)"
	git branch -M main
	git push -u origin main
