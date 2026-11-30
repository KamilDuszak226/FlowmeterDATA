PRACA DYPLOMOWA W SZABLONIE Z PROJEKTU WIKA_SZOPA.ZIP

Plik główny: main.tex
Silnik: XeLaTeX (nie pdfLaTeX).
Bibliografia: mybib.bib; BibTeX, styl naturemag.bst z dostarczonego szablonu.
Tekst: chapters/. Strona tytułowa, streszczenia i oświadczenia: frontmatter/.
Zdjęcia, wykresy i znaki graficzne: img/.
Dane oraz program Arduino: dane/. Obliczenia: analiza.py.
Carlito: fonts/ (nie wymaga instalowania czcionki w systemie).

OVERLEAF
Wgraj cały ZIP. W Settings -> Compiler wybierz XeLaTeX.
Ustaw Main document: main.tex. Recompile.

KOMPILACJA LOKALNA
Pełna dystrybucja TeX Live lub MiKTeX i pakiety wskazane w preambule.
Uruchom bash build.sh albo latexmk -xelatex main.tex.
Kolejność ręczna: XeLaTeX, BibTeX, XeLaTeX, XeLaTeX.

ADAPTACJA
Zachowano klasę mwbk, druk dwustronny, marginesy, interlinię, Carlito,
grafitowe linie i stopki oraz styl naturemag z projektu koleżanki.
Zachowano jej układ strony tytułowej; odstępy pionowe dopasowano do tytułu
i czerwonej uwagi o brakujących danych. Pozostawiono puste strony parzyste
przed streszczeniami i rozdziałami. Numeracja obejmuje stronę tytułową;
widoczne numery i grafitowe stopki zaczynają się od części głównej.
Przeniesiono siedem rozdziałów pracy, cztery dodatki, bibliografię i spisy.
Nie przeniesiono tekstu badań, bibliografii, dedykacji ani wyników koleżanki.
Informację o autorach szablonu pozostawiono w komentarzach LaTeX.

WERSJA ROBOCZA
Zachowano czerwone ramki i pola brakujących danych. Dodano dwie uwagi
przy niepodpisanych wzorach oświadczeń z szablonu. Ich treść wymaga
sprawdzenia z wymaganym formularzem przed złożeniem pracy.
Uzupełnij brakujące dane rzeczywistą dokumentacją. Nie usuwaj ograniczeń
pomiarowych przez samo ukrycie uwag. Dodatek A zawiera instrukcje autora;
usuń jego części instruktażowe po uzupełnieniu danych.
Nie dodano nowych pomiarów ani nie zmieniono interpretacji wyniku.

ODTWARZANIE ANALIZY
python3 analiza.py wymaga NumPy i Matplotlib. Skrypt zapisuje dane do dane/
i rysunki do img/. Wartości modelowe pozostają obliczeniami, a odtworzone
bufory WaveForms nie mają potwierdzonego przypisania do warunków prób.
