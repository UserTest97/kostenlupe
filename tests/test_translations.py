"""Run from the repository root with python -m unittest discover -s tests -p test_translations.py."""
from datetime import datetime
import re
import unittest
from xml.etree import ElementTree

import pages
import pages_en


def table(body):
    # The guide tables use XHTML-compatible markup. Ignore the surrounding HTML.
    rows = []
    for fragment in re.findall(r"<table>.*?</table>", body, re.S):
        for row in ElementTree.fromstring(fragment).findall("tbody/tr"):
            rows.append(["".join(cell.itertext()) for cell in row])
    return rows


class TranslationTest(unittest.TestCase):
    def setUp(self):
        self.de = {p["path"]: p for p in pages.PAGES if p.get("article")}
        self.en = {p["source"]: p for p in pages_en.PAGES if p.get("article")}

    def test_guide_coverage(self):
        self.assertEqual(self.de.keys(), self.en.keys())
        for path, de in self.de.items():
            with self.subTest(path=path):
                en = self.en[path]
                self.assertEqual(len(de.get("faq", [])), len(en["faq"]))
                self.assertEqual(list(map(len, table(de["body"]))), list(map(len, table(en["body"]))))
                self.assertEqual(de["body"].count('class="tldr"'), en["body"].count('class="tldr"'))
                for template in (pages.SAMPLE_LETTER, pages.RECORDS_LETTER):
                    self.assertEqual(template in de["body"], template in en["body"])

    def test_home(self):
        self.assertEqual(len(pages.HOME_FAQ), len(pages_en.HOME_FAQ))
        for pattern in (r'class="card"', r'class="cta"', r'name="q-[a-z]+"', r'<option value="[^"]+"'):
            self.assertEqual(re.findall(pattern, pages.HOME_BODY), re.findall(pattern, pages_en.HOME_BODY))

    def test_tables(self):
        def pairs(path):
            return zip(table(self.de[path]["body"]), table(self.en[path]["body"]), strict=True)

        for de, en in pairs("/heizkosten-kuerzen/"):
            self.assertEqual([re.findall(r"\d+", cell) for cell in de],
                             [re.findall(r"\d+", cell) for cell in en])
        for de, en in pairs("/nicht-umlagefaehige-nebenkosten/"):
            self.assertEqual(de[0], en[0])
        for de, en in pairs("/betriebskostenspiegel/"):
            self.assertEqual(re.findall(r"\d+\.\d+", de[1].replace(",", ".")),
                             re.findall(r"\d+\.\d+", en[1]))
            self.assertEqual(re.sub(r"\D", "", de[2]), re.sub(r"\D", "", en[2]))
        months = "– Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
        for de, en in pairs("/nebenkostenabrechnung-frist/"):
            dates = [datetime.strptime(d, "%d.%m.%Y") for d in re.findall(r"\d+\.\d+\.\d+", " ".join(de))]
            self.assertEqual([f"{d.day} {months[d.month]} {d.year}" for d in dates],
                             re.findall(r"\d+ [A-Za-z]+ \d{4}", " ".join(en)))
