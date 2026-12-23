# Napi összefoglaló

Magyar nyelvű terminálprogram. Minden indításkor lekéri a Microsoft, az Ericsson és az NVIDIA amerikai részvényárfolyamát, valamint a WTI nyersolaj határidős árát dollárban, hordónként. Alattuk megjelenik az aznapi bibliavers, a kommentár és a forrás linkje.

## Indítás WSL-ben

Python 3, Git és internetkapcsolat szükséges. A program kizárólag a Python beépített könyvtárait használja.

```bash
git clone https://github.com/ezolkov/napi-osszefoglalo.git
cd napi-osszefoglalo
python3 reszvenyek.py
```

Privát tároló esetén a klónozáshoz GitHub-hitelesítés szükséges. ZIP letöltése esetén a kicsomagolt mappában elég az utolsó parancs.

## Adatforrások

- A [Yahoo Finance](https://finance.yahoo.com/) JSON-válaszából a program a legutóbbi rendes kereskedési árat és időpontját olvassa ki. Az adatok késhetnek. Zárt piacon korábbi érték jelenhet meg.
- Az [Őrtorony ONLINE KÖNYVTÁR](https://wol.jw.org/hu/wol/h/r17/lp-h) oldaláról a gép helyi dátuma alapján választja ki a megfelelő napot. A DailyText osztály a HTML-ben a data-date attribútumot, majd a themeScrp és sb osztályú bekezdéseket keresi. Az oldal szerkezetének változása esetén ezt a részt kell ellenőrizni.

## Tesztelés

A tesztek internet nélkül futnak a projekt mappájából.

```bash
python3 -m unittest -v
```
