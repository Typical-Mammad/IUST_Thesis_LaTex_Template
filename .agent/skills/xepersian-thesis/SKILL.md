---
name: xepersian-thesis-converter
description: Extracts layout specifications from a Microsoft Word (.docx) thesis template and builds a clean, modular, XePersian-compliant LaTeX thesis template with visual PDF verification. Use whenever converting a Word thesis template to LaTeX, configuring Persian LaTeX documents, or debugging XePersian compilation issues.
---

# XePersian Thesis Template Converter & Builder

## Core Principles
1. **Never use `pandoc` for template conversion.** Pandoc generates bloated, fragile LaTeX preambles. Always extract layout specs programmatically and write clean, idiomatic LaTeX from scratch.
2. **Modular Architecture:** Separate layout configuration from content (`main.tex`, `preamble.tex`, `frontmatter/`, `chapters/`, `figures/`, `references.bib`).
3. **Verify Visually & Programmatically:** Never assume a successful compilation means a correct layout. Always check logs for warnings/errors and render pages to images for visual inspection.

---

## Phase 1: Word Template Specification Extraction
Before writing any `.tex` file, inspect the source `.docx` template using a Python script with `python-docx`.

1. Write and run a temporary inspection script to extract:
   - **Page Setup:** Paper size (A4/B5), margins (top, bottom, left, right, gutter), header/footer distances.
   - **Typography:** Primary Persian font, English font, font sizes for Normal text, Chapter titles, Section/Subsection headings, Captions, and Footnotes.
   - **Spacing:** Line spacing (single, 1.5, exact pt), paragraph spacing (before/after), first-line indentation.
   - **Structure:** Frontmatter order (Title page, Besmellah, Approval page, Dedication, Acknowledgment, Persian Abstract, TOC, List of Figures/Tables, Symbols) and Backmatter (References, Appendices, English Abstract, English Title page).
   - **Headers & Footers:** Page numbering style (Persian letters/numbers in frontmatter vs. Arabic/Persian numerals in mainmatter), running headers, and horizontal rules.
2. Save the extracted findings to a clean reference file named `template_spec.md` in the project root.

---

## Phase 2: Modular LaTeX Project Structure
Create the following directory layout:
```text
thesis/
├── main.tex
├── preamble.tex
├── references.bib
├── frontmatter/
│   ├── titlepage_fa.tex
│   ├── abstract_fa.tex
│   ├── abstract_en.tex
│   └── titlepage_en.tex
├── chapters/
│   └── ch1_introduction.tex
└── figures/
```

---

## Phase 3: Strict XePersian Rules (CRITICAL)
Violating these rules causes immediate compilation crashes or broken RTL rendering.

1. **Compiler:** Always use `xelatex` (via `latexmk -xelatex`). Never use `pdflatex` or `lualatex`.
2. **Package Loading Order:**
   - `\usepackage{xepersian}` **MUST be loaded LAST** in `preamble.tex` (even after `hyperref`, `cleveref`, `glossaries`, `listings`, and `tikz`).
   - Load `amsmath`, `amssymb`, `graphicx`, `geometry`, `setspace`, `fancyhdr`, `titlesec`, `booktabs`, `subcaption`, and `hyperref` **before** `xepersian`.
3. **Font Configuration:**
   - First, check installed Persian fonts on the system using `fc-list :lang=fa family | sort -u`.
   - Set fonts explicitly using `xepersian` commands:
     ```latex
     \settextfont[Scale=1.0]{XB Niloofar} % Replace with matched system font (e.g., B Nazanin, HM XNiloofar, Vazirmatn)
     \setlatintextfont[Scale=0.9]{Times New Roman} % Or Liberation Serif / TeX Gyre Termes
     \setdigitfont{XB Niloofar}
     ```
   - Never hardcode a font name without verifying it exists via `fc-list`.
4. **Bi-directional (RTL/LTR) Text Handling:**
   - Inline English words/acronyms inside Persian text: wrap with `\lr{English text}`.
   - Multi-line English blocks (e.g., English abstract, code blocks): wrap with `\begin{latin} ... \end{latin}`.
   - Use `\rl{...}` for inline Persian inside an English environment.
   - Use standard LaTeX math environments (`$...$`, `\[...\]`, `equation`, `align`) for equations; `xepersian` handles LTR math automatically.
5. **Persian Captions & Labels:**
   - Ensure chapter, figure, table, and bibliography titles match the university spec (e.g., `فصل`, `شکل`, `جدول`, `مراجع`).

---

## Phase 4: Compilation & Visual Verification Loop
1. Compile using `latexmk` with strict error halting and a command timeout:
   ```bash
   latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
   ```
2. Parse `main.log` for:
   - Any `!` LaTeX errors.
   - Missing font/character warnings (`Missing character`).
   - Severe `Overfull \hbox` warnings (> 10pt).
3. Render key pages (Title page, TOC, first page of Chapter 1, a page with a table/figure, English abstract) to PNG using `pdftoppm`:
   ```bash
   pdftoppm -png -r 150 -f 1 -l 5 main.pdf preview_page
   ```
4. Inspect the rendered images against `template_spec.md` (and the original Word document) to verify margins, alignment, RTL punctuation, headers/footers, and font rendering. Fix any discrepancies and re-compile.
5. Clean up temporary preview images once verification passes.