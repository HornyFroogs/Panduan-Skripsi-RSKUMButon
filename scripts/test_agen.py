import contextlib
from io import StringIO
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from agen import ROOT, search, revision, check_tex, check_word, check_pdf, consistency
import build


class AgentTests(unittest.TestCase):
    def setUp(self):
        working = tempfile.TemporaryDirectory()
        self.addCleanup(working.cleanup)
        self.folder = Path(working.name)
        self.tex = self.folder / "bab.tex"
        self.bib = self.folder / "pustaka.bib"
        self.bib.write_text("@book{asli,\ntitle={Uji}}\n", encoding="utf-8")

    def report(self, text):
        self.tex.write_text(text, encoding="utf-8")
        return "\n".join(check_tex(self.folder, None, "skripsi"))

    def test_lookup(self):
        with contextlib.redirect_stdout(StringIO()) as result:
            search("kemiripan")
        self.assertIn("#page=35", result.getvalue().splitlines()[0])

    def test_citations(self):
        output = self.report(r"""\parencite[15]{asli,hilang}
\verb|\cite{contoh}| % \cite{komentar}
\nocite{asli}""")
        self.assertIn("hilang tidak ada", output)
        self.assertNotIn("asli tidak ada", output)
        self.assertNotIn("contoh tidak ada", output)
        self.assertNotIn("komentar tidak ada", output)
        self.assertIn("nocite", output)

    def test_abstract(self):
        output = self.report(r"\begin{abstrak}"+"kata "*301+r"\cite{asli}\textbf{Kata kunci:} satu, dua\end{abstrak}")
        for part in ["Ringkas", "sitasi dalam abstrak", "3–5"]:
            self.assertIn(part, output)
        self.assertNotIn("sitasi dalam abstrak", "\n".join(check_tex(self.folder, None, "jurnal")))

    def test_mapping(self):
        output = self.report(r"""\section{Rumusan Masalah}\begin{enumerate}\item A\item B\end{enumerate}
\section{Tujuan Penelitian}\begin{enumerate}\item C\end{enumerate}
\section{Kesimpulan}\cite{asli}""")
        self.assertIn("Jumlah butir berbeda", output)
        self.assertIn("sitasi pada kesimpulan", output)
        self.assertIn("2 | B | —", output)

    def test_revision_never_invents_evidence(self):
        with contextlib.redirect_stdout(StringIO()) as result:
            revision(ROOT / "ai/examples/masukan.csv")
        self.assertEqual(result.getvalue().count("Belum diverifikasi"), 2)

    def test_rendered_documents(self):
        self.assertTrue(list(check_word(ROOT / "00-output/skripsi.docx", "skripsi")))
        self.assertFalse(any("referensi silang" in x for x in check_pdf(ROOT / "00-output/skripsi.pdf", "skripsi")))

    def test_private_configuration(self):
        (self.folder / "00-common").mkdir()
        (self.folder / "00-common/identitas.tex").write_text("tes", encoding="utf-8")
        with patch.object(build, "ROOT", self.folder):
            with self.assertRaises(RuntimeError):
                build.package(self.folder / "dist")


if __name__ == "__main__":
    unittest.main()
