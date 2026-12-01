# IUST B.Sc. Thesis LaTeX Template (XePersian)

<p align="center">
  <a href="#english">English</a> •
  <a href="#فارسی">فارسی</a>
</p>

---

<a id="english"></a>
## English

A clean, modular **XePersian** LaTeX template for **Iran University of Science and Technology (IUST)** B.Sc. theses, built to match the official university Word formatting guidelines.

### Features
* **Modular Structure:** Separate files for preamble, frontmatter, chapters, backmatter, figures, and bibliography.
* **IUST Formatting:** A4 paper, `2.54 cm` margins, dedicated centered chapter title pages, running headers with horizontal rules on body pages, and Abjad (`الف، ب، ...`) vs. Persian decimal page numbering.
* **Typography:** Configured for `B Nazanin` (14 pt body) and `Times New Roman` (12 pt Latin), plus a `\pnum{...}` helper macro for properly formatted Persian decimal numbers (e.g., `\pnum{۴/۶۵}`).
* **Bilingual Bibliography:** Ready for both Persian and English references via BibTeX (`ieeetr-fa` / `plain-fa`).

### Project Structure
```text
thesis/
├── main.tex                  # Main entry point
├── preamble.tex              # Packages, fonts, margins, headers/footers, macros
├── references.bib            # Persian & English BibTeX references
├── frontmatter/
│   ├── titlepage_fa.tex      # Persian cover page
│   ├── besmellah.tex         # Besmellah page
│   ├── originality.tex       # Originality declaration
│   ├── license.tex           # Library license page
│   ├── dedication.tex        # Dedication (optional)
│   ├── acknowledgment.tex    # Acknowledgments (optional)
│   ├── abstract_fa.tex       # Persian abstract & keywords
│   └── symbols.tex           # List of symbols/abbreviations
├── chapters/
│   ├── ch1_introduction.tex
│   ├── ch2_literature_review.tex
│   ├── ch3_methodology.tex
│   ├── ch4_results.tex
│   └── ch5_conclusion.tex
├── backmatter/
│   ├── appendix_a.tex        # Appendix
│   ├── abstract_en.tex       # English abstract & keywords
│   └── titlepage_en.tex      # English back cover
└── figures/                  # University logos & thesis figures
```

### Prerequisites
1. **TeX Live (Recommended):** Install [TeX Live](https://tug.org/texlive/) (includes `xelatex`, `xepersian`, and `latexmk`).
   * *Note:* Always compile with **XeLaTeX** (`xelatex`), never `pdflatex` or `lualatex`.
2. **Fonts:** Make sure **B Nazanin** (Regular & Bold) and **Times New Roman** are installed on your system.
   * **Windows Tip:** Right-click the `.ttf` font files and select **Install for all users** so TeX Live can detect them, then run `fc-cache -f -v` in PowerShell.
3. **Editor (Optional):** VS Code (or Antigravity) with the **LaTeX Workshop** extension.

### How to Compile
From inside the `thesis/` directory, run:

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```

To clean auxiliary build files:
```bash
latexmk -c
```

### Quick Customization
1. **Metadata & Covers:** Update your faculty, major, thesis title, student name, supervisor, and date in:
   * `thesis/frontmatter/titlepage_fa.tex`
   * `thesis/backmatter/titlepage_en.tex`
   * `thesis/preamble.tex` (running header title)
2. **Writing Chapters:** Edit the files inside `thesis/chapters/`.
   * Use `\lr{English text}` for inline English terms.
   * Use `\pnum{۴/۶۵}` for Persian decimal numbers so the slash direction renders correctly.

---

<a id="فارسی"></a>
<div dir="rtl">

## فارسی

قالب ماژولار و استاندارد **لاتک (XePersian)** برای پایان‌نامه کارشناسی **دانشگاه علم و صنعت ایران (IUST)**، طراحی‌شده منطبق با شیوه‌نامه و تمپلیت رسمی دانشگاه.

### ویژگی‌ها
* **ساختار ماژولار:** تفکیک کامل تنظیمات، صفحات ابتدایی، فصل‌ها، مراجع، پیوست‌ها و صفحات انگلیسی.
* **منطبق با شیوه‌نامه دانشگاه:** قطع A4، حاشیه ۲٫۵۴ سانتی‌متر از هر طرف، صفحه مجزا برای عنوان هر فصل، سرصفحه با خط جداکننده در صفحات متن، شماره‌گذاری ابجد برای صفحات آغازین و عددی فارسی برای متن اصلی.
* **تایپوگرافی استاندارد:** تنظیم‌شده با فونت `B Nazanin` (سایز ۱۴ برای متن) و `Times New Roman` (سایز ۱۲ برای متون انگلیسی)، به همراه ماکروی `\pnum{...}` برای نمایش صحیح اعداد اعشاری فارسی (مانند `\pnum{۴/۶۵}`).
* **مراجع دوزبانه:** پشتیبانی هم‌زمان از مراجع فارسی و انگلیسی با BibTeX.

### پیش‌نیازها
۱. **توزیع TeX Live:** نصب [TeX Live](https://tug.org/texlive/) (شامل `xelatex`، پکیج `xepersian` و `latexmk`).
   * *توجه:* کامپایل باید حتماً با موتور **XeLaTeX** انجام شود.
۲. **فونت‌ها:** نصب فونت‌های **B Nazanin** (معمولی و ضخیم/Bold) و **Times New Roman**.
   * **نکته مهم در ویندوز:** روی فایل‌های `.ttf` فونت راست‌کلیک کرده و حتماً گزینه **Install for all users** را بزنید تا `xelatex` فونت را بشناسد؛ سپس در PowerShell دستور `fc-cache -f -v` را اجرا کنید.
۳. **ویرایشگر (اختیاری):** استفاده از VS Code (یا Antigravity) به همراه اکستنشن **LaTeX Workshop**.

### نحوه کامپایل
وارد پوشه `thesis/` شوید و دستور زیر را اجرا کنید:

</div>

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```

<div dir="rtl">

برای پاک کردن فایل‌های موقت کامپایل:

</div>

```bash
latexmk -c
```

<div dir="rtl">

### شخصی‌سازی سریع
۱. **اطلاعات جلد و سرصفحه:** نام دانشکده، رشته، عنوان پایان‌نامه، نام دانشجو، استاد راهنما و تاریخ را در فایل‌های زیر ویرایش کنید:
   * `thesis/frontmatter/titlepage_fa.tex`
   * `thesis/backmatter/titlepage_en.tex`
   * `thesis/preamble.tex` (عنوان سرصفحه)
۲. **نگارش فصل‌ها:** متن هر فصل را در فایل مربوطه در پوشه `thesis/chapters/` بنویسید.
   * برای کلمات انگلیسی داخل متن فارسی از دستور `\lr{...}` استفاده کنید.
   * برای اعداد اعشاری فارسی از ماکروی `\pnum{۴/۶۵}` استفاده کنید تا جهت ممیز به درستی نمایش داده شود.

### مشارکت
در صورت مشاهده هرگونه مغایرت با آخرین نسخه شیوه‌نامه دانشگاه، می‌توانید یک Issue ثبت کنید یا Pull Request ارسال نمایید.

</div>