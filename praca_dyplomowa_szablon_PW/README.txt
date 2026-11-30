PRACA W PRZESŁANYM SZABLONIE WYDZIAŁU FIZYKI PW

Plik główny: praca_PL_nowe.tex
Preambuła: preambula_PL_nowe.tex
Bibliografia: bib.bib, BibTeX, styl unsrt (kolejność pierwszego cytowania).
Wszystkie zdjęcia, wykresy i znaki graficzne: img/.
Dane i program sterowania: dane/.

OVERLEAF
Wgraj całą zawartość ZIP-u. W Settings -> Compiler wybierz pdfLaTeX.
Main document: praca_PL_nowe.tex. Kliknij Recompile.
Ta wersja używa silnika i czcionek przesłanego szablonu;
poprzednia, odrębna wersja była przygotowana do XeLaTeX.

LOKALNIE
Pełna aktualna dystrybucja TeX Live lub MiKTeX, pakiety mwcls, polski,
fira, newtxsf oraz pakiety wymienione w preambule.
Kompilacja: bash build.sh lub latexmk -pdf praca_PL_nowe.tex.
Kolejność ręczna: pdfLaTeX, BibTeX, pdfLaTeX, pdfLaTeX.

ZMIANY
Klasa mwbk, druk dwustronny, marginesy i Fira Sans ze szablonu.
Strona tytułowa z WF_PL.png i inzynierska.png.
Streszczenia po jednej stronie, miejsca na podpisy.
Numeracja uwzględnia stronę tytułową jako 1; widoczna od wstępu.
Siedem rozdziałów: wyniki i dyskusja połączone w jeden.
Bibliografia, spisy rysunków i tabel oraz dodatki.
Usunięte teksty instruktażowe i przykładowa bibliografia szablonu.
Czerwone uwagi do uzupełnienia zachowane; instrukcja autora w dodatku A.

Szablon: Przemysław Michalski, z inspiracji Agaty Dorau;
zachowano informacje o autorstwie w komentarzach źródeł.

TREŚĆ
Nie dodano nowych pomiarów ani nie zmieniono interpretacji wyniku.
Uzupełnij czerwone ramki i pola rzeczywistymi danymi; nie ukrywaj ich
samym wyłączeniem wersji roboczej. Dodatek instruktażowy A usuń po
uzupełnieniu braków. Ostateczny zakres i wnioski sprawdź z promotorem.

analiza.py odtwarza dotychczasowe obliczenia; zapisuje wykresy do img/.
Wymaga NumPy i Matplotlib. Wyniki modelowe nie są pomiarami.
