# NDTS build. See docs/build.md.
DOC_LANG  ?= en
BUILD     := build/$(DOC_LANG)
DIST      := dist/$(DOC_LANG)
MASTER    := $(BUILD)/ndts.adoc
THEME     := assets/themes/ndts-theme.yml
FONTSDIR  := assets/fonts;GEM_FONTS_DIR
VERSION   ?= $(shell git describe --tags --always --dirty 2>/dev/null || echo dev)
ADOC      := tools/docker-asciidoctor.sh

.PHONY: help validate compile pdf html specimen fonts all clean

help:
	@echo "make validate   check src/ front matter and cross-links"
	@echo "make compile    show the LLM compile procedure (src/ -> build/)"
	@echo "make pdf        build $(DIST)/ndts.pdf  (DOC_LANG=$(DOC_LANG))"
	@echo "make html       build $(DIST)/ndts.html"
	@echo "make specimen   render the style specimen to dist/specimen.pdf"
	@echo "make fonts      re-download fonts into assets/fonts (needs fonttools)"
	@echo "make clean      remove dist/"

validate:
	python3 tools/validate.py

compile:
	@echo "The src/ -> build/ step is run by an LLM agent. Follow compiler/README.md."
	@echo "Inputs: src/outline.yml, src/**, src/evidence/sources.yml. Output: $(BUILD)/"

pdf: $(MASTER)
	@mkdir -p $(DIST)
	$(ADOC) asciidoctor-pdf \
	  -a pdf-theme=$(THEME) -a pdf-fontsdir="$(FONTSDIR)" \
	  -a revnumber="$(VERSION)" \
	  -D $(DIST) -o ndts.pdf $(MASTER)

html: $(MASTER)
	@mkdir -p $(DIST)
	$(ADOC) asciidoctor -a revnumber="$(VERSION)" -a imagesdir=../../assets -D $(DIST) -o ndts.html $(MASTER)

specimen:
	@mkdir -p dist
	$(ADOC) asciidoctor-pdf \
	  -a pdf-theme=$(THEME) -a pdf-fontsdir="$(FONTSDIR)" \
	  -D dist -o specimen.pdf assets/themes/specimen.adoc

fonts:
	tools/fetch-fonts.sh

all: validate pdf html

clean:
	rm -rf dist
