"""Browser regression test. Run python build.py first, then python tests/test_checker.py.
Requires Playwright for Python and its Chromium browser (playwright install chromium).
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import unittest

from playwright.sync_api import sync_playwright


class CheckerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        dist = Path(__file__).resolve().parents[1] / "dist"
        if not (dist / "en/index.html").exists():
            raise RuntimeError("Run python build.py before this test.")
        handler = partial(SimpleHTTPRequestHandler, directory=str(dist))
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        Thread(target=server.serve_forever, daemon=True).start()
        cls.addClassCleanup(server.server_close)
        cls.addClassCleanup(server.shutdown)
        cls.base = f"http://127.0.0.1:{server.server_port}"
        engine = sync_playwright().start()
        cls.addClassCleanup(engine.stop)
        cls.browser = engine.chromium.launch()
        cls.addClassCleanup(cls.browser.close)

    def test_deadline_does_not_change_item_deductions(self):
        for received in ("2026-05-29", "2026-06-01", "2026-06-05"):
            with self.subTest(received=received):
                page = self.browser.new_page()
                try:
                    page.goto(self.base)
                    page.locator("#abr-beginn").fill("2024-06-01")
                    page.locator("#abr-ende").fill("2025-05-31")
                    page.locator("#zugang").fill(received)
                    page.locator("#vorauszahlung").fill("700")
                    water = page.locator('tr').filter(has=page.locator('option[value="wasser"][selected]'))
                    water.locator(".r-amt").fill("750")
                    page.locator("#add-row-cat").select_option("verwaltung")
                    page.locator(".r-amt").last.fill("50")
                    letters = []
                    for lang in ("de", "en"):
                        if lang == "en":
                            page.locator(".lang-switch").click()
                        page.locator("#run").click()
                        decimal = "," if lang == "de" else "."
                        for selector in (".kpi.sum .v", ".total .tot b"):
                            shown = page.locator(selector).inner_text().replace("€", "").strip()
                            self.assertEqual(shown, f"50{decimal}00")
                        letters.append(page.locator("#brief").input_value())
                    self.assertEqual(*letters)
                    self.assertNotIn("Eine Nachforderung ist daher", letters[0])
                    self.assertNotIn("fristgerecht", letters[0])
                    if received != "2026-05-29":
                        self.assertIn("Bitte erläutern Sie, ob die Abrechnungsfrist", letters[0])
                finally:
                    page.close()


if __name__ == "__main__":
    unittest.main()
