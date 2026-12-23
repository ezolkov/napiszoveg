import unittest
from contextlib import redirect_stdout
from datetime import date
from io import StringIO
from unittest.mock import patch

import reszvenyek as app


class Tests(unittest.TestCase):
    def test_daily_text(self):
        parser = app.DailyText(date(2026, 12, 23))
        parser.feed("""
        <div class="tabContent" data-date="2026-12-22"><h2>Tegnap</h2></div>
        <div class="tabContent" data-date="2026-12-23T00:00:00.000Z">
          <h2>Ma</h2><p class="themeScrp"><em>Vers</em> <a>helye</a></p>
          <p class="sb">Első</p><p class="sb">Második</p></div>
        <div class="tabContent" data-date="2026-12-24"><h2>Holnap</h2></div>""")
        parser.close()
        self.assertEqual(parser.parts, ["Ma", "Vers helye", "Első", "Második"])

    def test_quotes_after_error(self):
        meta = dict(regularMarketPrice=70, regularMarketTime=1700000000, currency="USD")
        result = {"chart": {"result": [{"meta": meta}]}}
        output = StringIO()
        with patch.object(app, "fetch", side_effect=[OSError(), result, result, result]):
            with redirect_stdout(output):
                app.main()
        self.assertIn("Sikertelen", output.getvalue())
        self.assertIn("70.00 USD/hordó", output.getvalue())
