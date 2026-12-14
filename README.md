# nova-polana.pl

Statyczna strona Nova Polana Grill & Chill (Białystok, Kopernika 58 C).

- `site/` – gotowa strona (to wrzuca Vercel): `index`, `choinki`, `imprezy`, `miejsce`, `kontakt`, `404`
- `tools/build.py` – generuje podstrony HTML. Treści (np. godziny i ceny choinek w `CHOINKI`) zmieniasz tam, potem `python3 tools/build.py`
- `site/css/style.css`, `site/js/main.js` – wygląd i skrypty (klucz formularza Web3Forms: `NP.formKey` w main.js)

Poprzednie wersje (strona Jarmarku, stara strona React) są w historii gita.
