# Alias Glyphic: make venv, make build, make test. Logs and reports go to reports/.
PY      := .venv/bin/python
PYTHON  ?= $(shell command -v python3.14 || command -v python3)
SOURCES := $(shell find sources -type f -not -name '.DS_Store')

help:
	@echo "make venv    create .venv ($(PYTHON)) and install requirements.txt"
	@echo "make build   sources/ -> fonts/ (gftools builder, then tools/stat.py: STAT and woff2)"
	@echo "make test    fontbakery, Google Fonts profile, one report per family -> reports/fontbakery/"
	@echo "make clean   remove reports/ and the build stamp"

venv: .venv/touchfile

.venv/touchfile: requirements.txt
	test -d .venv || $(PYTHON) -m venv .venv
	$(PY) -m pip install -q -r requirements.txt
	touch .venv/touchfile

build: build.stamp

build.stamp: .venv/touchfile sources/config.yaml $(SOURCES) tools/stat.py
	rm -rf fonts && mkdir -p reports
	. .venv/bin/activate; gftools builder sources/config.yaml > reports/gftools-builder.log 2>&1 \
	  || (tail -20 reports/gftools-builder.log; exit 1)
	$(PY) tools/stat.py
	@find fonts -type f | sort
	touch build.stamp

# one run per family: AliasGlyphic-*, AliasGlyphicCondensed-*
test: build.stamp
	rm -rf reports/fontbakery && mkdir -p reports/fontbakery
	. .venv/bin/activate; for fam in $$(ls fonts/ttf/*.ttf | sed 's|.*/||; s|-.*||' | sort -u); do \
	  fontbakery check-googlefonts -l WARN --succinct \
	    --html reports/fontbakery/$$fam.html --ghmarkdown reports/fontbakery/$$fam.md \
	    fonts/ttf/$$fam-*.ttf > reports/fontbakery/$$fam.txt 2>&1; \
	  echo "$$fam: $$(grep 'ERROR:' reports/fontbakery/$$fam.txt)"; done

clean:
	rm -rf reports build.stamp

.PHONY: help venv build test clean
