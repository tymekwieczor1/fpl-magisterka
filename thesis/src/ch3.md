# Rozdział 3. Projekt i implementacja autorskiego modelu optymalizacyjnego

Nov 14, 2026 · @tymek

> **Uwaga robocza (usunąć przed złożeniem pracy).** Cytowanie w systemie oksfordzkim; przypisy stoją na końcu podrozdziałów i kontynuują numerację rozdziału 2 (który kończy się przypisem 63). Oznaczenie „s. \[strona\]” trzeba uzupełnić po sprawdzeniu źródła. Wszystkie liczby w rozdziale pochodzą z obliczeń zapisanych w repozytorium pracy.

## Wprowadzenie

Rozdział przedstawia model, który w części empirycznej pełni rolę algorytmicznego menedżera zespołu FPL. Model łączy dwa zadania wyodrębnione w podrozdziale 1.4.3: predykcję punktów zawodników i optymalizację składu oraz transferów. Opisano kolejno założenia i architekturę systemu (3.1), dane i ich weryfikację (3.2), zmienne objaśniające (3.3), model predykcyjny (3.4), model optymalizacyjny (3.5), procedurę symulacji i oceny (3.6), test prospektywny w bieżącym sezonie (3.7) oraz ograniczenia przyjętych rozwiązań (3.8).

Przy projektowaniu przyjęto zasadę, że każda decyzja modelu może korzystać wyłącznie z informacji dostępnych przed terminem danej kolejki. Zasada ta wyznacza sposób budowy zmiennych, uczenia modelu i symulacji sezonu. Jej naruszenie, nawet nieświadome, prowadzi do zawyżonych wyników, co pokazano na przykładzie w podrozdziale 3.2.4.

## 3.1. Założenia projektowe i architektura systemu

Model zaprojektowano jako system wspomagania decyzji w rozumieniu przedstawionym w podrozdziale 1.5.1. Składa się z trzech warstw: danych, modeli i rekomendacji. Przyjęto cztery założenia projektowe.

1. **Rozdzielenie predykcji i optymalizacji.** Model predykcyjny szacuje oczekiwaną liczbę punktów każdego zawodnika. Model optymalizacyjny traktuje te prognozy jako dane i wybiera najlepszą dopuszczalną kombinację. Dzięki temu można podmieniać model predykcyjny bez zmiany optymalizatora, co jest warunkiem weryfikacji hipotezy H4.
2. **Brak dostępu do informacji z przyszłości.** Prognoza i decyzja dla kolejki *t* powstają wyłącznie na podstawie danych z kolejek wcześniejszych oraz informacji znanych przed terminem (terminarz, ceny).
3. **Wierność zasadom gry.** Ograniczenia modelu odwzorowują zasady opisane w podrozdziale 2.2: budżet, strukturę składu, limit klubowy, formację, kapitana, darmowe i płatne transfery. Odstępstwa od zasad wymieniono jawnie w podrozdziale 3.8.
4. **Powtarzalność.** Cały proces jest zapisany w postaci kodu w języku Python, a losowość algorytmów jest kontrolowana stałym ziarnem. Te same dane wejściowe dają te same wyniki.

Tabela 3.1 przedstawia moduły systemu w kolejności przetwarzania.

**Tabela 3.1.** Moduły systemu i ich funkcje

| Warstwa | Moduł | Funkcja | Wynik |
| --- | --- | --- | --- |
| Dane | wczytanie danych | połączenie sezonów w jeden zbiór zawodnik × kolejka | panel danych |
| Dane | zmienne objaśniające | średnie kroczące z przeszłych kolejek, terminarz, cena | 40 zmiennych |
| Modele | model predykcyjny | prognoza punktów każdego zawodnika na 3 kolejki naprzód | prognozy |
| Modele | model optymalizacyjny | wybór składu, wyjściowej jedenastki, kapitana i transferów | decyzja na kolejkę |
| Rekomendacje | symulacja sezonu | wykonanie decyzji, naliczenie rzeczywistych punktów | wynik strategii |
| Rekomendacje | ocena | porównanie z punktami odniesienia, testy statystyczne | tabele wyników |

Źródło: opracowanie własne.

System zaimplementowano w języku Python z użyciem bibliotek pandas (przetwarzanie danych), scikit-learn (model predykcyjny) i PuLP z solwerem CBC (optymalizacja). Kod, dane pośrednie i wyniki są przechowywane w repozytorium z kontrolą wersji, co pozwala odtworzyć każdy wynik przedstawiony w rozdziale 4.

## 3.2. Dane

### 3.2.1. Zakres danych

Badanie obejmuje cztery zakończone sezony Premier League, od 2022/23 do 2025/26, oraz trwający sezon 2026/27. Dane z sezonów zakończonych pochodzą z otwartego repozytorium archiwalnych danych FPL⁶⁴, a dane sezonu bieżącego z oficjalnego interfejsu danych FPL (zob. podrozdział 2.5). Początek okresu wyznacza dostępność oficjalnych metryk oczekiwanych (xG, xA), które FPL publikuje od sezonu 2022/23.

Sezon 2022/23 służy wyłącznie do uczenia modelu. Sezony 2023/24, 2024/25 i 2025/26 są sezonami testowymi: dla każdej ich kolejki model przygotowuje prognozę i decyzję, a następnie kolejka ta zasila zbiór uczący dla kolejek późniejszych. Sezon 2026/27 jest przedmiotem testu prospektywnego (podrozdział 3.7).

### 3.2.2. Przygotowanie danych

Jednostką obserwacji jest para zawodnik–kolejka. Dane źródłowe mają postać jednego wiersza na występ zawodnika w meczu, dlatego wymagały trzech przekształceń.

1. **Agregacja kolejek podwójnych.** W niektórych kolejkach drużyna rozgrywa dwa mecze. Statystyki z obu meczów zsumowano, a liczbę meczów zapisano w osobnej zmiennej. Zawodnik drużyny, która w danej kolejce nie gra, nie ma w niej obserwacji.
2. **Trwały identyfikator zawodnika.** Identyfikator zawodnika w FPL zmienia się co sezon. Do łączenia sezonów użyto stałego kodu zawodnika, który organizator utrzymuje między sezonami.
3. **Trudność meczu.** Do każdej obserwacji dołączono ocenę trudności meczu (FDR) z perspektywy drużyny zawodnika oraz informację, czy mecz odbywa się u siebie. W kolejkach podwójnych są to średnie z obu meczów.

Tabela 3.2 przedstawia otrzymany zbiór.

**Tabela 3.2.** Charakterystyka zbioru danych według sezonów

| Sezon | Rola w badaniu | Obserwacje (zawodnik × kolejka) | Zawodnicy | Kolejki z meczami | Obserwacje z kolejek podwójnych | Średnia liczba punktów |
| --- | --- | --- | --- | --- | --- | --- |
| 2022/23 | uczenie | 24 957 | 778 | 37 | 1 548 | 1,27 |
| 2023/24 | test | 28 742 | 865 | 38 | 983 | 1,09 |
| 2024/25 | test | 27 231 | 804 | 38 | 374 | 1,22 |
| 2025/26 | test | 29 338 | 841 | 38 | 419 | 1,17 |
| Razem |  | 110 268 |  |  | 3 324 | 1,18 |

Źródło: obliczenia własne na podstawie danych z repozytorium V. Ananda, op. cit.

### 3.2.3. Rozkład zmiennej objaśnianej

Zmienną objaśnianą jest liczba punktów FPL zdobytych przez zawodnika w kolejce. Jej rozkład jest silnie prawoskośny (współczynnik skośności 3,15). W 59,5% obserwacji zawodnik nie pojawił się na boisku, a w 61,4% zdobył zero punktów. W 86,8% obserwacji wynik nie przekracza 2 punktów, a tylko w 1,9% wynosi co najmniej 10. Średnia dla wszystkich obserwacji to 1,18 punktu, a dla zawodników, którzy zagrali, 2,88 punktu. Najwyższy wynik w zbiorze to 29 punktów.

Z rozkładu tego wynikają dwa wnioski dla dalszych kroków. Po pierwsze, najważniejszą informacją dla prognozy jest to, czy zawodnik w ogóle zagra, co uzasadnia osobną grupę zmiennych opisujących minuty gry (hipoteza H3). Po drugie, miary błędu liczone dla wszystkich obserwacji są zdominowane przez zawodników, którzy nie grają i nigdy nie trafią do składu. Dlatego obok miar ogólnych zastosowano miarę ograniczoną do zawodników o najwyższych prognozach (podrozdział 3.6.3).

### 3.2.4. Weryfikacja danych i wykluczenie zmiennej xP

Dane źródłowe sprawdzono pod kątem kompletności kolejek, powtórzonych obserwacji i braków w zmiennych. Jedynym istotnym problemem okazała się zmienna *xP*, opisywana w repozytorium jako liczba punktów oczekiwanych wyznaczona przez FPL. Początkowo planowano użyć jej jako punktu odniesienia dla trafności prognoz. Analiza wykazała jednak, że zawiera ona informację o wyniku kolejki, której dotyczy. Zjawisko, w którym do modelu trafia informacja niedostępna w chwili prognozy, określa się w literaturze jako przeciek danych (*data leakage*)⁶⁵.

Przeprowadzono dwa testy. W pierwszym ograniczono się do zawodników, którzy rozegrali co najmniej 60 minut zarówno w kolejce *t*, jak i w kolejce poprzedniej, aby wyłączyć wpływ informacji o kontuzjach. Następnie oszacowano regresję liniową wartości *xP* w kolejce *t* względem punktów zdobytych w kolejce *t* − 1 i w kolejce *t*. Prognoza sporządzona przed meczem opiera się na wynikach wcześniejszych, powinna więc być z nimi związana silniej niż z wynikiem meczu, którego dotyczy. Tymczasem współczynnik przy punktach z kolejki *t* był w każdym sezonie wyższy niż przy punktach z kolejki poprzedniej.

W drugim teście zmienną *xP* potraktowano jak prognozę i przekazano do modelu optymalizacyjnego opisanego w podrozdziale 3.5. Strategia ta zdobywała przeciętnie od 86 do 91 punktów w kolejce, podczas gdy model predykcyjny opisany w podrozdziale 3.4 zdobywał 56–59 punktów, a średnia menedżerów wynosi około 50–53 punktów. Wynik tego rzędu jest nieosiągalny bez wiedzy o przebiegu meczów. Tabela 3.3 zestawia wyniki obu testów.

**Tabela 3.3.** Testy przecieku informacji w zmiennej xP

| Sezon | Kolejki bez wartości xP | Liczba obserwacji w regresji | Współczynnik przy punktach z kolejki *t* − 1 | Współczynnik przy punktach z kolejki *t* | Średni wynik kolejki: strategia oparta na xP | Średni wynik kolejki: model własny | Średni wynik kolejki: pełna wiedza o wynikach |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2023/24 | 1 | 5 562 | 0,307 | 0,349 | 89,4 | 58,4 | 153,8 |
| 2024/25 | 3 | 5 324 | 0,308 | 0,336 | 85,8 | 58,8 | 145,5 |
| 2025/26 | 27 | 1 596 | 0,333 | 0,368 | 91,0 | 56,1 | 149,3 |

Źródło: obliczenia własne. Średnie wyniki kolejek przed odjęciem kosztów transferów; dla strategii opartej na xP tylko kolejki, w których zmienna jest dostępna.

Na tej podstawie zmienną *xP* wykluczono z badania. Nie jest ona ani zmienną objaśniającą, ani punktem odniesienia. Oficjalne prognozy FPL są natomiast zapisywane na bieżąco, przed terminem każdej kolejki, w ramach testu prospektywnego (podrozdział 3.7). Przypadek ten ma też znaczenie ogólniejsze: pokazuje, że błąd w danych może dać wyniki pozornie znakomite, a jego wykrycie wymaga celowego testu, a nie tylko kontroli formalnej.

> **Przypisy do podrozdziału 3.2**
>
> ⁶⁴ V. Anand, *Fantasy-Premier-League* \[repozytorium danych\], op. cit.
>
> ⁶⁵ S. Kaufman, S. Rosset, C. Perlich, O. Stitelman, *Leakage in Data Mining: Formulation, Detection, and Avoidance*, „ACM Transactions on Knowledge Discovery from Data” 2012, vol. 6, nr 4, s. 1–21.

## 3.3. Zmienne objaśniające

### 3.3.1. Zasada konstrukcji

Wszystkie zmienne opisujące dotychczasową grę zawodnika są średnimi kroczącymi liczonymi wyłącznie z jego poprzednich kolejek. Wartość zmiennej dla kolejki *t* nie zawiera żadnej statystyki z kolejki *t*. Statystyki przeliczono na jeden mecz, aby kolejki podwójne nie zawyżały średnich. Średnie liczono w oknach 3, 5 i 10 ostatnich kolejek zawodnika, co pozwala modelowi ważyć formę krótko- i długookresową i ogranicza wpływ pojedynczego wyniku (zob. efekt świeżości w podrozdziale 1.3.3). Okna obejmują także kolejki z poprzedniego sezonu, dzięki czemu model ma informację o zawodniku już w pierwszej kolejce nowego sezonu.

Drugą grupę stanowią informacje znane przed terminem kolejki: trudność meczu, gra u siebie lub na wyjeździe, liczba meczów w kolejce, pozycja i cena zawodnika.

### 3.3.2. Grupy zmiennych

Zmienne podzielono na sześć grup. Podział ten jest podstawą weryfikacji hipotez H2 i H3, ponieważ pozwala usuwać z modelu całe grupy i obserwować skutki.

**Tabela 3.4.** Grupy zmiennych objaśniających

| Grupa | Zmienne | Liczba zmiennych |
| --- | --- | --- |
| Podstawowe | pozycja (cztery zmienne zero-jedynkowe), cena, liczba meczów w kolejce, liczba wcześniejszych obserwacji zawodnika | 7 |
| Punkty historyczne | średnie kroczące punktów, punktów bonusowych, wskaźnika BPS i czystych kont w oknach 3, 5 i 10 kolejek | 12 |
| Metryki oczekiwane | średnie kroczące xG, xA, sumy xG i xA oraz oczekiwanych goli straconych przez drużynę w oknach 3, 5 i 10 kolejek | 12 |
| Minuty gry | średnie kroczące minut i występów w podstawowym składzie w oknach 3 i 5 kolejek, minuty w ostatniej kolejce, odsetek występów trwających co najmniej 60 minut w 5 kolejkach | 6 |
| Terminarz | ocena trudności meczu (FDR), udział meczów u siebie | 2 |
| Wkład defensywny | średnia krocząca punktów za wkład defensywny z 5 kolejek (dostępna od sezonu 2025/26) | 1 |
| Razem |  | 40 |

Źródło: opracowanie własne.

Grupa „minuty gry” jest operacjonalizacją pojęcia oczekiwanych minut (*expected minutes*) z hipotezy H3. Model nie otrzymuje gotowej prognozy minut, lecz zmienne, z których sam może ją wyprowadzić: czy zawodnik ostatnio grał, jak długo i czy zaczynał mecze w podstawowym składzie.

### 3.3.3. Warianty zbioru zmiennych

Do weryfikacji hipotez przygotowano pięć wariantów modelu, które różnią się wyłącznie zbiorem zmiennych.

**Tabela 3.5.** Warianty modelu predykcyjnego

| Wariant | Grupy zmiennych | Liczba zmiennych | Hipoteza |
| --- | --- | --- | --- |
| Pełny | wszystkie | 40 | H1, H4 |
| Punkty historyczne | podstawowe, punkty historyczne, minuty, terminarz | 27 | H2 |
| Metryki oczekiwane | podstawowe, metryki oczekiwane, minuty, terminarz | 27 | H2 |
| Bez minut | wszystkie poza minutami gry | 34 | H3 |
| Bez terminarza | wszystkie poza terminarzem | 38 | H3 |

Źródło: opracowanie własne.

Hipotezę H2 weryfikuje porównanie wariantu „punkty historyczne” z wariantem „metryki oczekiwane”: oba mają tę samą liczbę zmiennych i różnią się tylko jedną grupą. Hipotezę H3 weryfikuje porównanie strat, jakie model pełny ponosi po usunięciu minut gry i po usunięciu terminarza.

## 3.4. Model predykcyjny

### 3.4.1. Wybór metody

Do prognozowania punktów zastosowano wzmacnianie gradientowe (*gradient boosting*) na drzewach decyzyjnych. Metoda buduje model jako sumę wielu płytkich drzew, z których każde kolejne uczy się błędów popełnionych przez poprzednie⁶⁶. Wybrano ją z trzech powodów. Dobrze radzi sobie z zależnościami nieliniowymi i interakcjami, które wynikają z progowego systemu punktacji (podrozdział 2.2.3). Obsługuje braki danych bez dodatkowych zabiegów, co ma znaczenie dla zawodników z krótką historią. Jest wreszcie standardową metodą dla danych tabelarycznych, więc wyniki nie zależą od nietypowego wyboru narzędzia.

Wykorzystano implementację z biblioteki scikit-learn⁶⁷ w wariancie opartym na histogramach. Parametry modelu przedstawia tabela 3.6. Ustalono je z góry i nie zmieniano w trakcie badania. Zrezygnowano z doboru parametrów na danych testowych, ponieważ prowadziłby on do dopasowania modelu do sezonów, na których jest oceniany.

**Tabela 3.6.** Parametry modelu predykcyjnego

| Parametr | Wartość |
| --- | --- |
| Funkcja straty | błąd kwadratowy |
| Liczba drzew | 300 |
| Współczynnik uczenia | 0,05 |
| Maksymalna liczba liści w drzewie | 31 |
| Minimalna liczba obserwacji w liściu | 50 |
| Regularyzacja L2 | 1,0 |
| Ziarno generatora liczb losowych | 42 |

Źródło: opracowanie własne.

### 3.4.2. Uczenie kroczące

Model jest uczony od nowa przed każdą kolejką sezonu testowego. Zbiór uczący obejmuje wszystkie obserwacje wcześniejsze niż prognozowana kolejka, począwszy od sezonu 2022/23. Zbiór uczący rośnie więc z każdą kolejką: prognoza dla pierwszej kolejki sezonu 2023/24 opiera się na około 25 tysiącach obserwacji, a dla ostatniej kolejki sezonu 2025/26 na około 110 tysiącach. Odpowiada to sytuacji menedżera, który z każdą kolejką dysponuje dłuższą historią.

### 3.4.3. Prognozy na kilka kolejek naprzód

Model optymalizacyjny planuje transfery w horyzoncie trzech kolejek, potrzebuje więc prognoz dla kolejek *t*, *t* + 1 i *t* + 2. Wszystkie trzy powstają w tym samym momencie, przed kolejką *t*. Zmienne opisujące formę zawodnika są w nich identyczne, bo późniejsze wyniki nie są jeszcze znane. Różnią się tylko zmienne terminarza: trudność meczu, gra u siebie i liczba meczów w danej kolejce. Zawodnik drużyny, która w danej kolejce nie gra, otrzymuje prognozę równą zeru.

### 3.4.4. Heurystyka bazowa

Punktem odniesienia dla modelu jest prosta reguła: prognozą punktów zawodnika jest średnia liczba punktów na mecz z jego pięciu ostatnich kolejek, pomnożona przez liczbę meczów w prognozowanej kolejce. Reguła ta odpowiada potocznemu pojęciu „formy” i jest przykładem prostej heurystyki w rozumieniu podrozdziału 1.3.4. Nie wymaga uczenia ani żadnych parametrów poza długością okna.

> **Przypisy do podrozdziałów 3.3–3.4**
>
> ⁶⁶ J.H. Friedman, *Greedy Function Approximation: A Gradient Boosting Machine*, „The Annals of Statistics” 2001, vol. 29, nr 5, s. 1189–1232.
>
> ⁶⁷ F. Pedregosa i in., *Scikit-learn: Machine Learning in Python*, „Journal of Machine Learning Research” 2011, vol. 12, s. 2825–2830.

## 3.5. Model optymalizacyjny

### 3.5.1. Charakter zadania

Model optymalizacyjny przyjmuje prognozy punktów jako dane i wybiera decyzję dla bieżącej kolejki: skład, wyjściową jedenastkę, kapitana i transfery. Zadanie zapisano jako problem programowania całkowitoliczbowego mieszanego (MILP), będący wielowymiarowym uogólnieniem problemu plecakowego (zob. podrozdział 1.4.3). Model obejmuje horyzont *H* = 3 kolejek. Planuje skład na trzy kolejki naprzód, ale wykonywana jest tylko decyzja dla pierwszej z nich, a w następnej kolejce zadanie rozwiązuje się od nowa z aktualnymi danymi. Takie postępowanie określa się jako planowanie w horyzoncie kroczącym (*rolling horizon*)⁶⁸.

### 3.5.2. Oznaczenia

Niech *P* oznacza zbiór zawodników rozważanych w danej kolejce, a *K* = {0, 1, 2} zbiór kolejnych kolejek horyzontu (0 to kolejka bieżąca). Dane wejściowe i zmienne decyzyjne zestawia tabela 3.7.

**Tabela 3.7.** Oznaczenia w modelu optymalizacyjnym

| Symbol | Znaczenie | Typ |
| --- | --- | --- |
| *ê*ₚₖ | prognoza punktów zawodnika *p* w kolejce *k* | dana |
| *c*ₚ | cena zawodnika *p* | dana |
| *pos*(*p*), *klub*(*p*) | pozycja i klub zawodnika *p* | dana |
| *S*₀ | skład przed bieżącą kolejką | dana |
| *B*₀ | środki w banku przed bieżącą kolejką | dana |
| *F*₀ | liczba dostępnych darmowych transferów | dana |
| *x*ₚₖ | zawodnik w składzie (1) lub nie (0) | binarna |
| *s*ₚₖ | zawodnik w wyjściowej jedenastce | binarna |
| *r*ₚₖ | zawodnik jest kapitanem | binarna |
| *b*ₚₖ, *q*ₚₖ | zakup i sprzedaż zawodnika | binarne |
| *h*ₖ | liczba płatnych transferów | całkowita, ≥ 0 |
| *f*ₖ | darmowe transfery dostępne w kolejce następnej | całkowita, 0–5 |
| *m*ₖ | środki w banku po kolejce *k* | ciągła, ≥ 0 |

Źródło: opracowanie własne.

### 3.5.3. Funkcja celu

Model maksymalizuje zdyskontowaną sumę oczekiwanych punktów w horyzoncie, pomniejszoną o koszty płatnych transferów:

```latex
\max \; \sum_{k \in K} \delta^{k} \left[ \sum_{p \in P} \hat{e}_{pk} \left( s_{pk} + r_{pk} + \beta \,(x_{pk} - s_{pk}) \right) - 4\, h_{k} \right]
```

Składnik *s*ₚₖ + *r*ₚₖ odpowiada punktom wyjściowej jedenastki z podwojeniem punktów kapitana. Składnik z wagą β = 0,1 przypisuje niewielką wartość zawodnikom rezerwowym, którzy wchodzą do gry, gdy zawodnik wyjściowy nie wystąpi. Współczynnik dyskontowy δ = 0,9 zmniejsza wagę kolejek odleglejszych, ponieważ prognozy na dalsze kolejki są mniej pewne. Wartości β i δ ustalono z góry, analogicznie do parametrów modelu predykcyjnego.

### 3.5.4. Ograniczenia

Ograniczenia odwzorowują zasady gry opisane w podrozdziale 2.2. Dla każdej kolejki *k* horyzontu muszą być spełnione następujące warunki.

Struktura składu i limit klubowy (dla pozycji *j* ∈ {GK, DEF, MID, FWD} o wymaganej liczebności *n*ⱼ = 2, 5, 5, 3 oraz dla każdego klubu *l*):

```latex
\sum_{p:\, pos(p)=j} x_{pk} = n_{j}, \qquad \sum_{p:\, klub(p)=l} x_{pk} \le 3
```

Wyjściowa jedenastka i jej formacja (dolne granice *d*ⱼ = 1, 3, 2, 1 i górne *g*ⱼ = 1, 5, 5, 3):

```latex
\sum_{p \in P} s_{pk} = 11, \qquad d_{j} \le \sum_{p:\, pos(p)=j} s_{pk} \le g_{j}
```

Kapitan wybierany spośród wyjściowej jedenastki, a jedenastka spośród składu:

```latex
\sum_{p \in P} r_{pk} = 1, \qquad r_{pk} \le s_{pk} \le x_{pk}
```

Ciągłość składu między kolejkami (skład zmienia się wyłącznie przez zakupy i sprzedaże), gdzie *x*ₚ,₋₁ = 1 dla zawodników ze składu *S*₀:

```latex
x_{pk} = x_{p,k-1} + b_{pk} - q_{pk}, \qquad b_{pk} + q_{pk} \le 1
```

Bilans środków, gdzie *m*₋₁ = *B*₀:

```latex
m_{k} = m_{k-1} + \sum_{p \in P} c_{p} \,(q_{pk} - b_{pk}), \qquad m_{k} \ge 0
```

Darmowe i płatne transfery. Liczba transferów w kolejce to *n*ₖ = Σₚ *b*ₚₖ. Transfery wykraczające poza pulę darmowych są płatne, a niewykorzystane darmowe transfery przechodzą na kolejną kolejkę, przy czym przybywa jeden transfer na kolejkę, a ich liczba nie może przekroczyć pięciu. Przy *f*₋₁ = *F*₀:

```latex
n_{k} - h_{k} \le f_{k-1}, \qquad f_{k} \le f_{k-1} - (n_{k} - h_{k}) + 1, \qquad 0 \le f_{k} \le 5
```

Nierówność w drugim warunku wystarcza, ponieważ model nie ma powodu zaniżać liczby darmowych transferów, które zmniejszają przyszłe koszty. Przed pierwszą kolejką sezonu skład jest pusty, budżet wynosi 100,0 mln, a transfery są bezpłatne i nieograniczone, zgodnie z zasadami gry.

### 3.5.5. Rozwiązanie zadania

Aby ograniczyć rozmiar zadania, w każdej kolejce rozważa się 30 zawodników na pozycję o najwyższej sumie prognoz w horyzoncie oraz wszystkich zawodników aktualnego składu, czyli najwyżej 135 osób. Zadanie z taką pulą ma około dwa tysiące zmiennych binarnych. Rozwiązano je solwerem CBC za pośrednictwem biblioteki PuLP z limitem 60 sekund. We wszystkich 912 zadaniach rozwiązanych w badaniu (osiem strategii, trzy sezony, 38 kolejek) solwer znalazł rozwiązanie optymalne, zwykle w czasie poniżej sekundy.

Wicekapitanem zostaje zawodnik wyjściowej jedenastki o drugiej najwyższej prognozie. Kolejność zawodników na ławce wyznaczają prognozy, od najwyższej.

> **Przypis do podrozdziału 3.5**
>
> ⁶⁸ S.P. Sethi, G. Sorger, *A Theory of Rolling Horizon Decision Making*, „Annals of Operations Research” 1991, vol. 29, nr 1, s. 387–415.

## 3.6. Procedura symulacji i oceny

### 3.6.1. Symulacja sezonu

Każdą strategię oceniono przez symulację pełnego sezonu na danych historycznych (*backtest*). Symulacja przebiega w pętli po 38 kolejkach sezonu testowego. W każdej kolejce:

1. model predykcyjny, uczony wyłącznie na kolejkach wcześniejszych, przygotowuje prognozy na trzy kolejki naprzód (podrozdział 3.4);
2. model optymalizacyjny wyznacza decyzję dla bieżącej kolejki przy aktualnym składzie, banku i liczbie darmowych transferów (podrozdział 3.5);
3. decyzja zostaje rozliczona według rzeczywistych punktów zawodników, z automatycznymi zmianami zawodników, którzy nie wystąpili, oraz z przejęciem podwojenia przez wicekapitana, gdy kapitan nie zagra (zob. podrozdział 2.2.1);
4. od wyniku odejmuje się po 4 punkty za każdy płatny transfer, a skład, bank i liczba darmowych transferów przechodzą do kolejnej kolejki.

Wynikiem symulacji jest liczba punktów netto w każdej kolejce i w całym sezonie. Taki wynik można bezpośrednio porównać ze średnim wynikiem menedżerów w tej samej kolejce.

### 3.6.2. Strategie porównywane

Tabela 3.8 przedstawia osiem strategii oceniane w każdym sezonie testowym. Wszystkie korzystają z tego samego modelu optymalizacyjnego i różnią się wyłącznie źródłem prognoz lub swobodą transferów. Dzięki temu różnice w wynikach można przypisać jakości prognoz, a nie innym czynnikom.

**Tabela 3.8.** Strategie oceniane w symulacji

| Strategia | Źródło prognoz | Transfery | Rola w badaniu |
| --- | --- | --- | --- |
| Model pełny | model predykcyjny, 40 zmiennych | tak | główna strategia algorytmiczna (H1) |
| Punkty historyczne | wariant bez metryk oczekiwanych | tak | H2, H4 |
| Metryki oczekiwane | wariant bez punktów historycznych | tak | H2, H4 |
| Bez minut | wariant bez zmiennych o minutach gry | tak | H3, H4 |
| Bez terminarza | wariant bez FDR i gry u siebie | tak | H3, H4 |
| Heurystyka | średnia punktów z 5 kolejek | tak | prosty punkt odniesienia (H4) |
| Skład zamrożony | model pełny | nie (skład z kolejki 1) | wartość aktywnego zarządzania |
| Wiedza pełna | rzeczywiste punkty | tak | górna granica wyniku |

Źródło: opracowanie własne.

Strategia „wiedza pełna” nie jest wykonalna w rzeczywistości, bo korzysta z wyników meczów przed ich rozegraniem. Pokazuje natomiast, ile punktów dałoby się zdobyć przy idealnych prognozach i tych samych zasadach gry, a więc jak wiele punktów traci się przez niepewność. Strategia „skład zamrożony” co kolejkę wybiera tylko jedenastkę i kapitana ze składu wybranego przed sezonem.

### 3.6.3. Miary oceny

Oceniano osobno trafność prognoz i jakość decyzji, co wynika bezpośrednio z hipotezy H4.

**Miary trafności prognoz** liczono dla wszystkich obserwacji sezonu testowego:

- pierwiastek błędu średniokwadratowego (RMSE) i średni błąd bezwzględny (MAE);
- współczynnik korelacji rang Spearmana między prognozą a wynikiem, liczony osobno dla każdej kolejki i uśredniony; mierzy, czy model poprawnie porządkuje zawodników;
- RMSE dla 50 zawodników o najwyższej prognozie w każdej kolejce; mierzy trafność tam, gdzie zapadają decyzje (zob. mechanizm asymetrii błędów w podrozdziale 1.4.4).

**Miarą jakości decyzji** jest suma punktów netto strategii oraz jej przewaga nad średnim wynikiem menedżerów, liczona jako suma różnic w poszczególnych kolejkach.

### 3.6.4. Testy statystyczne

Wyniki kolejek są silnie zmienne, dlatego przewagę strategii oceniano testami istotności. Jednostką analizy jest kolejka. Dla każdej strategii obliczono różnicę między jej wynikiem a średnim wynikiem menedżerów w każdej kolejce i zastosowano trzy procedury:

- test *t* dla prób zależnych, sprawdzający, czy średnia różnica jest różna od zera;
- test rangowanych znaków Wilcoxona⁶⁹, który nie wymaga założenia o normalności rozkładu różnic;
- przedział ufności 95% dla sumy różnic metodą bootstrap⁷⁰, czyli przez 10 000-krotne losowanie kolejek ze zwracaniem.

Te same testy zastosowano do porównań par strategii, np. wariantu „metryki oczekiwane” z wariantem „punkty historyczne”. Testy wykonano dla każdego sezonu osobno oraz łącznie dla 114 kolejek trzech sezonów testowych. Przyjęto poziom istotności 0,05.

### 3.6.5. Operacjonalizacja hipotez

Tabela 3.9 łączy hipotezy z podrozdziału 1.7.3 z porównaniami i kryteriami ich weryfikacji.

**Tabela 3.9.** Operacjonalizacja hipotez badawczych

| Hipoteza | Porównanie | Miara | Kryterium potwierdzenia |
| --- | --- | --- | --- |
| H1 | model pełny a średnia menedżerów | suma punktów netto | dodatnia przewaga, istotna na poziomie 0,05 w łącznej próbie 114 kolejek |
| H2 | wariant „metryki oczekiwane” a wariant „punkty historyczne” | RMSE, MAE, korelacja Spearmana | niższy błąd wariantu z metrykami oczekiwanymi we wszystkich sezonach |
| H3 | strata po usunięciu minut a strata po usunięciu terminarza | wzrost RMSE względem modelu pełnego | większy wzrost po usunięciu minut we wszystkich sezonach |
| H4 | sześć strategii prognostycznych w trzech sezonach (18 par model × sezon) | korelacja rang między RMSE a przewagą punktową | brak silnej, spójnej zależności; duże różnice punktowe przy zbliżonej trafności |

Źródło: opracowanie własne.

W przypadku H2 i H3 wyniki przedstawiono też w kategoriach punktów zdobytych przez strategię, aby pokazać, czy różnice w trafności przełożyły się na decyzje. Ta dodatkowa perspektywa łączy obie hipotezy z hipotezą H4.

> **Przypisy do podrozdziału 3.6**
>
> ⁶⁹ F. Wilcoxon, *Individual Comparisons by Ranking Methods*, „Biometrics Bulletin” 1945, vol. 1, nr 6, s. 80–83.
>
> ⁷⁰ B. Efron, *Bootstrap Methods: Another Look at the Jackknife*, „The Annals of Statistics” 1979, vol. 7, nr 1, s. 1–26.

## 3.7. Test prospektywny w sezonie 2026/27

Symulacja na danych historycznych, nawet przeprowadzona starannie, nie wyklucza całkowicie wpływu wiedzy badacza o przebiegu tych sezonów na decyzje projektowe. Dlatego obok niej prowadzony jest test prospektywny: model podejmuje decyzje w trwającym sezonie 2026/27, przed rozegraniem meczów, a ich wyniki są rozliczane dopiero po zakończeniu kolejki.

Procedura testu jest zautomatyzowana. Dwa razy w tygodniu program pobiera aktualne dane z oficjalnego interfejsu FPL, rozlicza zakończone kolejki i, jeśli zbliża się termin kolejnej, uczy model na wszystkich dostępnych danych i zapisuje decyzję. Decyzja trafia do repozytorium z kontrolą wersji wraz z datą zapisu, co dokumentuje, że powstała przed terminem kolejki i nie była później zmieniana. Wirtualny menedżer startuje z budżetem 100,0 mln i dalej podlega tym samym zasadom co w symulacji. Z przyczyn technicznych decyzja dla kolejki 11 nie została zapisana w terminie, dlatego test obejmuje kolejki od 12. do 38.

Test prospektywny różni się od symulacji historycznej w dwóch punktach.

1. **Informacja o dostępności.** Interfejs FPL podaje przed terminem kolejki szacowane prawdopodobieństwo występu zawodników zgłoszonych jako kontuzjowani lub zawieszeni. W teście prospektywnym prognoza na bieżącą kolejkę jest mnożona przez to prawdopodobieństwo. W danych historycznych tej informacji nie zachowano, więc symulacja jej nie uwzględnia.
2. **Oficjalne prognozy FPL.** Przy każdej decyzji zapisywane są oficjalne prognozy punktów publikowane przez organizatora przed terminem kolejki. Pozwala to porównać model z prognozą organizatora w sposób wolny od opisanego w podrozdziale 3.2.4 przecieku informacji.

Wyniki testu prospektywnego zostaną przedstawione w rozdziale 4 w zakresie kolejek rozegranych do czasu złożenia pracy.

## 3.8. Ograniczenia modelu i podsumowanie rozdziału

### 3.8.1. Uproszczenia i ograniczenia

Model upraszcza zasady gry i problem decyzyjny w kilku punktach. Każde z tych uproszczeń działa raczej na niekorzyść modelu niż na jego korzyść, więc uzyskane wyniki należy traktować jako ostrożne oszacowanie możliwości podejścia algorytmicznego.

1. **Brak chipów.** Model nie korzysta z chipów Wildcard, Free Hit, Triple Captain i Bench Boost, z których korzystają menedżerowie tworzący punkt odniesienia.
2. **Uproszczone ceny.** Cena sprzedaży zawodnika jest równa jego bieżącej cenie, a w horyzoncie planowania ceny są stałe. Model pomija regułę zachowania połowy wzrostu ceny (podrozdział 2.2.4) i nie próbuje zarabiać na zmianach cen.
3. **Brak informacji o dostępności w symulacji.** Model nie wie o kontuzjach ogłoszonych przed terminem kolejki, które zna każdy uważny menedżer.
4. **Krótki horyzont i ograniczona pula.** Planowanie obejmuje trzy kolejki, a optymalizator rozważa do 135 zawodników. Model może więc pominąć zawodników taniego segmentu oraz okazje odleglejsze niż trzy kolejki.
5. **Brak modelowania niepewności.** Optymalizator traktuje prognozy jak wartości pewne i nie uwzględnia ich rozrzutu ani korelacji między zawodnikami tej samej drużyny. Jest więc podatny na klątwę optymalizatora opisaną w podrozdziale 1.4.4.
6. **Stałe parametry.** Parametry modelu predykcyjnego i optymalizacyjnego ustalono z góry i nie dobierano ich. Unika to dopasowania do danych testowych, ale oznacza, że model nie jest optymalny pod względem tych parametrów.
7. **Zmiana zasad punktacji.** Punkty za wkład defensywny wprowadzono w sezonie 2025/26, a danych sprzed tego sezonu nie da się przeliczyć według nowych zasad (podrozdział 2.5.4). Model uczony głównie na starszych danych może więc gorzej przewidywać punkty obrońców i defensywnych pomocników w sezonie 2025/26.

### 3.8.2. Podsumowanie

Rozdział przedstawił system wspomagania decyzji złożony z modelu predykcyjnego i modelu optymalizacyjnego. Model predykcyjny prognozuje punkty zawodników na podstawie 40 zmiennych zbudowanych wyłącznie z informacji dostępnych przed terminem kolejki. Model optymalizacyjny w horyzoncie kroczącym wyznacza skład i transfery zgodnie z zasadami gry. Pięć wariantów zbioru zmiennych, heurystyka, skład zamrożony i strategia z pełną wiedzą tworzą układ porównań, który pozwala zweryfikować hipotezy H1–H4. Weryfikacja danych pokazała też, że jedna ze zmiennych dostępnych w danych źródłowych zawiera informację z przyszłości, i została ona wykluczona. Rozdział 4 przedstawia wyniki symulacji trzech sezonów testowych i testu prospektywnego.

## Bibliografia (nowe pozycje wykorzystane w rozdziale 3)

Pozycje cytowane już w rozdziałach 1 i 2 pominięto. Układ alfabetyczny.

Efron B., *Bootstrap Methods: Another Look at the Jackknife*, „The Annals of Statistics” 1979, vol. 7, nr 1, s. 1–26.

Friedman J.H., *Greedy Function Approximation: A Gradient Boosting Machine*, „The Annals of Statistics” 2001, vol. 29, nr 5, s. 1189–1232.

Kaufman S., Rosset S., Perlich C., Stitelman O., *Leakage in Data Mining: Formulation, Detection, and Avoidance*, „ACM Transactions on Knowledge Discovery from Data” 2012, vol. 6, nr 4, s. 1–21.

Pedregosa F., Varoquaux G., Gramfort A., Michel V., Thirion B., Grisel O., Blondel M., Prettenhofer P., Weiss R., Dubourg V., Vanderplas J., Passos A., Cournapeau D., Brucher M., Perrot M., Duchesnay É., *Scikit-learn: Machine Learning in Python*, „Journal of Machine Learning Research” 2011, vol. 12, s. 2825–2830.

Sethi S.P., Sorger G., *A Theory of Rolling Horizon Decision Making*, „Annals of Operations Research” 1991, vol. 29, nr 1, s. 387–415.

Wilcoxon F., *Individual Comparisons by Ranking Methods*, „Biometrics Bulletin” 1945, vol. 1, nr 6, s. 80–83.
