import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import bibcheck
import doctor
import privacy
import thesis
import zotero


class Checks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "demo"
        thesis.create(self.root, thesis.BUILTIN, "main.tex")
        (self.root / "private").mkdir()

    def test_bib(self):
        path = self.root / "private/test.bib"
        good = r'''@string{jn = "Test"}
@article(abc, title="a {B} and \"C", journal=jn # " extra", author={A}, year=2026)
@book{second, title={{TeX} test}, year=2020, editor={A}}'''
        self.assertEqual(bibcheck.parse(good, path), ["abc", "second"])
        for bad in ("@article{a,title={Missing brace}", "@article{key,title=}", "@book{key,title={x} year=2000}",
                    "@misc{k,title={a},title={b}}", '@article{key, title="wrong}'):
            with self.assertRaises(ValueError):
                bibcheck.parse(bad, path)

    def test_bad_export_keeps_previous(self):
        old = self.root / "private/combined.bib"
        old.write_text("original")
        (self.root / "private/zotero.bib").write_text("@article{bad,title={unclosed}")
        with self.assertRaisesRegex(ValueError,"zotero.bib"):
            thesis.sync(self.root)
        self.assertEqual(old.read_text(),"original")

    def test_stale_and_expected(self):
        target = self.root / "private/bbt.bib"
        def simulate(*args):
            target.write_text("@book{test,year=2025,title={A},author={B}}")
            return {"key":"A"}
        with patch.object(zotero, "rpc", side_effect=simulate):
            zotero.configure(self.root,"//Test",0,"test")
        with patch.object(zotero, "rpc", return_value={"key":"A"}):
            with self.assertRaisesRegex(ValueError,"pending"):
                zotero.configure(self.root,"//Test",0,"test")
        target.unlink()
        with patch.object(zotero, "rpc", side_effect=simulate):
            with self.assertRaisesRegex(ValueError,"引用键"):
                zotero.configure(self.root,"//Test",0,"not-there")

    def test_log(self):
        log = self.root / "main.log"
        log.write_text("chapters/a.tex:18: Undefined control sequence\nOverfull \\hbox\nCitation 'a' undefined")
        messages = doctor.diagnose(log)
        self.assertEqual(len(messages),3)
        self.assertIn("未定义命令",messages[0])
        self.assertIn("a.tex:18",messages[0])

    def test_pdf(self):
        from pypdf import PdfWriter
        from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject
        local = self.root / "config/local.tex"
        local.write_text(r"\xdusetup{info={student-id={987654321},author={Someone}}}")
        pdf = self.root / "test.pdf"
        for word, author, status in [("Sample", "",0), ("987 654 321","",1),("Sample","Someone",1),("","",2)]:
            writer = PdfWriter()
            writer.add_metadata({"/Author":author})
            page = writer.add_blank_page(width=300,height=300)
            font = DictionaryObject({NameObject("/Type"):NameObject("/Font"),NameObject("/Subtype"):NameObject("/Type1"),
                                     NameObject("/BaseFont"):NameObject("/Helvetica")})
            page[NameObject("/Resources")] = DictionaryObject({NameObject("/Font"):DictionaryObject({NameObject("/F1"):font})})
            stream = DecodedStreamObject()
            stream.set_data(f"BT /F1 12 Tf 10 40 Td ({word}) Tj ET".encode())
            page[NameObject("/Contents")] = writer._add_object(stream)
            writer.write(str(pdf))
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(privacy.scan(pdf,privacy.terms(self.root)),status)
            self.assertNotIn("Someone",output.getvalue())
            self.assertNotIn("987",output.getvalue())
