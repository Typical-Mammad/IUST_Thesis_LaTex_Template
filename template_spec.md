# Thesis Template Specification (`template-projeh1402.docx`)

- **Total Sections:** 17
- **Total Paragraphs:** 345
- **Total Tables:** 1

## 1. Page Setup

- **Paper Size (Section 1):** 21.0 cm × 29.7 cm
- **Margins (Top / Bottom / Left / Right / Gutter):** 2.54 / 2.54 / 2.54 / 2.54 / 0.0 cm
- **Header / Footer Distance (Section 1):** 1.5 cm / 1.8 cm

- All sections share the same paper size and margins.

## 2. Typography & Styles

### Used Paragraph Styles

| Style Name | Count | Persian Font (`cs`) | Persian Size (pt) | Latin Font | Latin Size (pt) | Bold (`cs`) | Alignment | RTL | Line Spacing | Space Before/After (pt) | First-Line Indent (cm) |
|---|---:|---|---:|---|---:|---|---|---|---|---|---|
| متن | 126 | Lotus | 14.0 | Times New Roman | 12.0 | None | lowKashida | True | 1.2x (auto) | -/- | - |
| Normal | 55 | Lotus | 14.0 | Times New Roman | 12.0 | None | - | True | 1.0x (auto) | -/- | - |
| متن پيوسته | 22 | - | - | - | - | None | lowKashida | None | 1.2x (auto) | -/- | - |
| متن روي جلد انگليسي | 18 | - | - | - | 14.0 | True | center | False | 1.2x (auto) | -/- | - |
| متن روي جلد | 15 | - | - | - | - | True | center | None | - | -/- | - |
| toc 2 | 13 | Zar | - | - | - | None | - | None | 0.9x (auto) | -/- | - |
| تيتر اول | 13 | Lotus | 18.0 | Times New Roman | 16.0 | True | - | True | 1.0x (auto) | 30.0/24.0 | - |
| List Paragraph | 11 | - | - | - | - | None | - | None | - | -/- | - |
| Title2 | 8 | - | 16.0 | - | 14.0 | True | both | None | - | -/18.0 | - |
| table of figures | 8 | Zar | - | - | - | None | - | None | - | -/- | - |
| toc 1 | 7 | Zar | - | - | - | True | - | None | - | 12.0/- | - |
| toc 3 | 7 | Zar | - | - | - | None | - | None | 0.9x (auto) | -/- | - |
| فصل | 7 | Titr | 30.0 | Times New Roman | 26.0 | True | center | True | 1.5x (auto) | -/- | - |
| تيتر دوم | 7 | Lotus | 16.0 | Times New Roman | 14.0 | True | - | True | 1.0x (auto) | 36.0/24.0 | - |
| تيتر سوم | 6 | - | - | - | - | True | - | None | 1.2x (auto) | 18.0/- | - |
| شماره گذاري مراجع | 5 | - | 12.0 | - | 10.0 | None | - | None | - | -/6.0 | - |
| عنوان فهرست | 3 | - | 16.0 | - | 14.0 | True | center | None | - | -/12.0 | - |
| تاريخ روي جلد | 2 | - | 12.0 | - | - | True | center | None | 1.0x (auto) | -/- | - |
| Title1 | 2 | - | 18.0 | - | 16.0 | True | center | None | - | -/15.0 | - |
| عنوان پايان‌نامه | 1 | Titr | 22.0 | - | 20.0 | True | center | None | - | -/- | - |
| فهرست علائم | 1 | Lotus | - | - | - | None | - | None | - | -/- | - |
| toc 8 | 1 | Zar | - | - | - | None | - | None | - | -/- | - |
| بالانويس جدول | 1 | Lotus | 12.0 | Times New Roman | 9.0 | None | center | True | 0.85x (auto) | 30.0/5.0 | - |
| شکل - جدول | 1 | - | 10.0 | - | 9.0 | None | center | None | 1.0x (auto) | -/- | - |
| زيرنويس شکل | 1 | Lotus | 12.0 | Times New Roman | 9.0 | None | center | True | 0.85x (auto) | 10.0/30.0 | - |
| فرمول | 1 | Lotus | - | Times New Roman | 12.0 | True | - | True | 1.0x (auto) | 18.0/18.0 | - |
| متن (انگليسي) | 1 | - | - | - | - | None | - | False | 1.0x (auto) | -/- | - |
| عنوان پايان‌نامه انگليسي | 1 | - | 22.0 | - | 20.0 | True | center | False | - | 12.0/12.0 | - |
| تاريخ روي جلد انگليسي | 1 | - | - | - | - | None | - | False | - | -/- | - |

### Direct Run-Level Font Overrides Observed

- **Persian (`cs`) fonts:** {'B Nazanin': 570, 'Cambria': 3}
- **Latin fonts:** {'Calibri': 246, 'Cambria': 3, 'IRANSans': 1}
- **Persian (`cs`) font sizes (pt):** {12.0: 247, 16.0: 5, 14.0: 3}

## 3. Headers, Footers & Numbering

| Section | Header Dist (cm) | Footer Dist (cm) | Diff 1st Page | Page Num Format | Start | Header Text | Header Border | Footer PAGE Field |
|---:|---:|---:|---|---|---|---|---|---|
| 1 | 1.5 | 1.8 | False | arabicAbjad | - | - | No | No |
| 2 | 1.5 | 1.8 | True | arabicAbjad | 1 | (linked to prev) | No | Yes |
| 3 | 1.5 | 1.8 | True | arabicAbjad | - | - | No | Yes |
| 4 | 1.8 | 1.8 | True | decimal | 1 | عنوان پروژه پایانی | Yes | Yes |
| 5 | 1.5 | 1.8 | True | decimal (inherited) | - | - | No | No |
| 6 | 1.8 | 1.8 | False | decimal (inherited) | - | عنوان پروژه پایانی | Yes | Yes |
| 7 | 1.5 | 1.8 | True | decimal (inherited) | - | - | No | No |
| 8 | 1.8 | 1.8 | False | decimal (inherited) | - | عنوان پروژه پایانی | Yes | Yes |
| 9 | 1.5 | 1.8 | True | decimal (inherited) | - | - | No | No |
| 10 | 1.8 | 1.8 | False | decimal (inherited) | - | عنوان پروژه پایانی | Yes | Yes |
| 11 | 1.5 | 1.8 | True | decimal (inherited) | - | - | No | No |
| 12 | 1.8 | 1.8 | False | decimal (inherited) | - | عنوان پروژه پایانی | Yes | Yes |
| 13 | 1.5 | 1.8 | True | decimal (inherited) | - | - | No | No |
| 14 | 1.8 | 1.8 | False | decimal (inherited) | - | عنوان پروژه پایانی | Yes | Yes |
| 15 | 1.5 | 1.8 | True | decimal (inherited) | - | - | No | No |
| 16 | 1.8 | 1.8 | False | decimal (inherited) | - | عنوان پروژه پایانی | Yes | Yes |
| 17 | 1.5 | 1.8 | True | decimal | 1 | - | No | No |

## 4. Document Structure & Visual Elements

### Section 1
- `[Embedded Image — Needs visual confirmation for exact sizing/placement]`
- `[Embedded Image — Needs visual confirmation for exact sizing/placement]`

### Section 2
- **[Title1]** تأييديه‌ي صحت و اصالت نتايج
- **[Title1]** مجوز بهره‌برداري از پايان‌نامه
- **[Title2]** تقديم به: (اختياري)
- **[Title2]** تشكر و قدرداني: (اختياري)
- **[Title2]** چکيده

### Section 3
- **[عنوان فهرست]** فهرست مطالب
- **[toc 1]** فصل 1: کلیات و مفاهیم اولیه	1
- **[toc 1]** فصل 2: مروري بر منابع	3
- **[toc 1]** فصل 3: روش تحقيق	6
- **[toc 1]** فصل 4: نتايج و تفسير آنها	9
- **[toc 1]** فصل 5: جمع‌بندي و پيشنهادها	11
- **[toc 1]** مراجع	13
- **[toc 1]** پيوست‌ها	15
- **[عنوان فهرست]** فهرست اشکال
- **[عنوان فهرست]** فهرست جداول

### Section 4

### Section 5

### Section 6
- `[Embedded Image — Needs visual confirmation for exact sizing/placement]`

### Section 7

### Section 8

### Section 9

### Section 10

### Section 11

### Section 12

### Section 13
- **[فصل]** مراجع

### Section 14
- **[Title2]** مراجع

### Section 15
- **[فصل]** پيوست‌ها

### Section 16
- **[Title2]** پيوست الف
- **[Title2]** پیوست‌ها نسبت به متن اصلی دارای اهمیت کمتری می باشند، اما در راستای تکمیل اطلاعات مخاطب و خواننده گزارش مفید واقع می شوند. متن اصلی گزارش بایستی به گونه ای تنظیم شود که مستقل از پیوست ها نیز قابل درک و فهم باشد.

### Section 17
- **[متن]** Abstract:
- **[متن (انگليسي)]** Abstract …
- `[Embedded Image — Needs visual confirmation for exact sizing/placement]`

### Notes Requiring Visual Confirmation
- Persian title page logo placement, spacing, and font sizes `[Needs visual confirmation]`
- Besmellah calligraphy image sizing and vertical centering `[Needs visual confirmation]`
- Approval & license pages checkbox/signature alignment `[Needs visual confirmation]`
- English title page (back cover) layout and logo placement `[Needs visual confirmation]`
