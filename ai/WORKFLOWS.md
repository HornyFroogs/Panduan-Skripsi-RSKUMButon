# AI Workflows

## Answer a guideline question
Identify the topic, locate the source in SOURCE-INDEX.yaml, read the relevant official PDF page, compare template implementation if relevant, and distinguish official rules from implementation. Cite only verified page numbers.

## Audit a proposal
Identify document version and stage; read the official guide and proposal template; check preliminary pages and Chapters I–III; assess consistency among problem, objectives, theory, method, and analysis; inspect references and formatting; report each finding with location, certainty, source, and correction.

## Audit a final thesis
Check preliminary pages, Chapters I–V, method/results consistency, tables, figures, equations, units, appendices, citations, references, and document-wide formatting. Report unresolved questions.

## Create a revision matrix
Record comment ID, reviewer if known, original feedback, actual revised page/paragraph, action taken, and status. Determine page numbers from the latest document, never guess from an old version.

## Edit Word documents
Keep an untouched copy. Inspect section breaks, styles, tables, images, headers, footers, and page numbering. Make minimal requested changes. Preserve cover and layout unless asked. Compare before/after and inspect exported PDF visually.

## Change shared templates
Find all dependents of 00-common files, assess cross-stage impact, build all affected documents, inspect rendered outputs, and update AI documentation when implementation changes.

## Completion report
List changed files, summary, successful checks, checks not performed, and remaining decisions.

## Validate repository changes

Run `python3 scripts/validate_ai_docs.py` with PyYAML installed and `bash scripts/test_menu.sh` for the build script tests. In a disposable copy, run `./menu.sh cek`, `./menu.sh bersih`, `./menu.sh pdf semua` and `./menu.sh pdf contoh`. Confirm that all nine PDFs were rebuilt. Check the final LaTeX logs for unresolved citations and the build logs for duplicate destinations. Verify that the links for Table 5.1 and Table L2.1 lead to different pages.
