# Source Authority and Conflict Resolution

## Authority order
1. Official current university/program guideline: 00-pedoman/pedoman.pdf.
2. Later official decisions that explicitly supersede it, if authenticity and effective date are verified.
3. Templates and shared styles: 01-formulir/ through 04-skripsi/ and 00-common/.
4. README and 00-panduan/panduan-latex.md.
5. 00-contoh/ as examples only.
6. ai/ as explanatory material subordinate to primary sources.

## Conflict procedure
1. Record both conflicting statements and their file paths.
2. Determine whether the conflict concerns policy, explanation, or template implementation.
3. Check the official guideline and relevant page.
4. If unresolved, label PERLU KONFIRMASI. Never guess or silently modify shared templates.

## Known conflict requiring review
Indentation is documented as 1 cm in README and 00-common/skripsi-bab.sty, but 00-panduan/panduan-latex.md states 1.27 cm. Verify the official PDF before selecting a normative value.

README describes 1.5 line spacing while the LaTeX style uses setstretch 1.43 with a comment relating it to Word appearance. Keep Word display settings and LaTeX implementation distinct; test rendered output.

For each rule record an ID, statement, status, source path, verified PDF page, review date, and decision notes.
