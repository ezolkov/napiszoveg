"""Árfolyamok és napi szöveg. Futtatás: python3 reszvenyek.py"""
import json
import textwrap
from html.parser import HTMLParser
from shutil import get_terminal_size
from datetime import datetime
from urllib.parse import quote
from urllib.request import Request, urlopen


def fetch(path):
    request = Request("https://query1.finance.yahoo.com/" + path,
                      headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(request, timeout=10) as response:
        return json.load(response)


class DailyText(HTMLParser):
    def __init__(self, day):
        super().__init__()
        self.date = day.isoformat()
        self.active = False
        self.tag = None
        self.parts = []

    def handle_starttag(self, tag, attrs):
        info = dict(attrs)
        classes = info.get("class", "").split()
        if "tabContent" in classes:
            self.active = info.get("data-date", "")[:10] == self.date
        if self.active and (tag == "h2" or
                            (tag == "p" and {"themeScrp", "sb"}.intersection(classes))):
            self.tag = tag
            self.buffer = []

    def handle_data(self, data):
        if self.tag:
            self.buffer.append(data)

    def handle_endtag(self, tag):
        if tag == self.tag:
            self.parts.append(" ".join("".join(self.buffer).split()))
            self.tag = None


def show_daily_text():
    day = datetime.now().date()
    url = f"https://wol.jw.org/hu/wol/h/r17/lp-h/{day.year}/{day.month}/{day.day}"
    parser = DailyText(day)
    print("\nŐrtorony ONLINE KÖNYVTÁR")
    try:
        with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=10) as response:
            parser.feed(response.read().decode("utf-8"))
            parser.close()
        if len(parser.parts) < 3 or not all(parser.parts[:3]):
            raise ValueError("Az adott nap szövege nem található.")
        heading, verse, *comments = parser.parts
        width = max(20, min(88, get_terminal_size().columns - 1))
        print(f"{day.year}. {heading.lower()}")
        print("\nNapi szöveg")
        print(textwrap.fill(verse, width))
        print("\nKommentár")
        for paragraph in comments:
            print(textwrap.fill(paragraph, width))
    except (OSError, ValueError) as error:
        print(f"A napi szöveg nem érhető el ({error})")
    print(url)


def main():
    print(f"{'Eszköz':12}{'Kód':9}{'Árfolyam':>17}   Utolsó kötés (helyi idő)")
    for company, symbol in [("Microsoft", "MSFT"), ("Ericsson", "ERIC"),
                            ("NVIDIA", "NVDA"), ("WTI olaj", "CL=F")]:
        try:
            data = fetch(f"v8/finance/chart/{quote(symbol, safe='')}?interval=1d&range=1d")
            meta = data["chart"]["result"][0]["meta"]
            when = datetime.fromtimestamp(meta["regularMarketTime"]).astimezone()
            price = f"{meta['regularMarketPrice']:.2f} {meta['currency']}"
            if symbol == "CL=F":
                price += "/hordó"
            print(f"{company:12}{symbol:9}{price:>17}   {when:%Y-%m-%d %H:%M:%S %Z}")
        except (OSError, ValueError, KeyError, TypeError, IndexError, OverflowError) as error:
            print(f"{company:12}Sikertelen lekérés ({error})")
    print("\nYahoo Finance • A WTI határidős árfolyam. Az adatok késhetnek.")


if __name__ == "__main__":
    main()
    show_daily_text()
