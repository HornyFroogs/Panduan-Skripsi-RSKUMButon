# Source Authority and Conflict Resolution

## Authority order
1. Official current university/program guideline: 00-pedoman/pedoman.pdf.
2. Later official decisions that explicitly supersede it, if authenticity and effective date are verified.
3. Templates and shared styles: 01-formulir/ through 05-jurnal/ and 00-common/.
4. README and 00-panduan/panduan-latex.md.
5. 00-contoh/ as examples only.
6. ai/ as explanatory material subordinate to primary sources.

## Conflict procedure
1. Record both conflicting statements and their file paths.
2. Determine whether the conflict concerns policy, explanation, or template implementation.
3. Check the official guideline and relevant page.
4. If unresolved, label PERLU KONFIRMASI. Never guess or silently modify shared templates.

## Verified indentation values

The first line of a paragraph starts 1 cm from the left margin ([guide, section 3.3, PDF page 28, printed page 19](../00-pedoman/pedoman.pdf#page=28)). The 1.27 cm hanging indent applies to the second and subsequent lines of a bibliography entry ([PDF page 25](../00-pedoman/pedoman.pdf#page=25)). The Markdown guide now matches the chapter style. Check the official PDF if older exports differ.

README describes 1.5 line spacing while the LaTeX style uses setstretch 1.43 with a comment relating it to Word appearance. Keep Word display settings and LaTeX implementation distinct; test rendered output.

For each rule record an ID, statement, status, source path, verified PDF page, review date, and decision notes.
