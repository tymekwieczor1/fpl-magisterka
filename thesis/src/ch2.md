# Rozdział 2. Charakterystyka środowiska symulacyjnego Fantasy Premier League jako modelu zarządzania kapitałem ludzkim

Nov 11, 2026 · @tymek

> **Uwaga robocza (usunąć przed złożeniem pracy).** Cytowanie w systemie oksfordzkim zgodnie z zasadami dyplomowania WZ UW. Numer w indeksie górnym odsyła do przypisu, który w tym dokumencie stoi na końcu podrozdziału, a w Wordzie trafi na dół strony. Numeracja przypisów jest ciągła i kontynuuje rozdział 1 (który kończy się przypisem 39). Oznaczenie „s. \[strona\]” trzeba uzupełnić po sprawdzeniu źródła.

## Wprowadzenie

Rozdział 1 wykazał, że decyzje alokacyjne w warunkach niepewności i ograniczeń zasobowych są podatne na systematyczne błędy poznawcze, a narzędzia algorytmiczne mogą te błędy ograniczać. Celem rozdziału 2 jest opisanie środowiska, w którym ta teza zostanie zweryfikowana empirycznie, oraz uzasadnienie, dlaczego gra Fantasy Premier League (FPL) może służyć jako model rzeczywistych problemów zarządczych.

Rozdział składa się z sześciu części. Podrozdział 2.1 przedstawia istotę i skalę gry. Podrozdział 2.2 opisuje obowiązujące w sezonie 2026/27 zasady jako system ograniczeń decyzyjnych. Podrozdziały 2.3 i 2.4 interpretują te zasady w dwóch perspektywach zarządczych: zarządzania kapitałem ludzkim oraz alokacji portfelowej. Podrozdział 2.5 charakteryzuje dane dostępne w środowisku FPL, a 2.6 podsumowuje zalety i ograniczenia przyjętego modelu.

## 2.1. Gry fantasy i Fantasy Premier League – istota i skala

Gry typu *fantasy sport* polegają na kompletowaniu wirtualnego zespołu z rzeczywistych zawodników danej ligi. Wynik zespołu zależy od statystyk, jakie zawodnicy osiągają w prawdziwych meczach. Uczestnik nie wpływa więc na przebieg zdarzeń sportowych, lecz wyłącznie na dobór i zarządzanie składem. Z perspektywy nauk o zarządzaniu oznacza to, że gra mierzy jakość decyzji alokacyjnych, a nie umiejętności wykonawcze.

Charakter tych gier był przedmiotem badań dotyczących relacji między umiejętnościami a przypadkiem. D. Getty i współautorzy zaproponowali miarę udziału umiejętności w wynikach różnych rozgrywek i wykazali, że w grach fantasy umiejętności mają istotny wpływ na wynik⁴⁰. Jednocześnie wariancja wyników w krótkim okresie jest wysoka. Ta własność jest kluczowa dla projektu badania: trafność strategii należy oceniać w długim horyzoncie, a nie na podstawie pojedynczych kolejek.

Fantasy Premier League jest oficjalną grą fantasy angielskiej Premier League. Według danych organizatora na koniec sezonu 2022/23 w grze zarejestrowanych było około 11,4 mln menedżerów, na koniec sezonu 2023/24 – 10,9 mln, 2024/25 – 11,5 mln, a 2025/26 – 13,1 mln⁴¹. Liczby te obejmują wszystkie zarejestrowane zespoły, w tym nieaktywne i zakładane wielokrotnie przez te same osoby, dlatego należy je traktować jako górne oszacowanie liczby rzeczywistych uczestników.

Nawet przy tym zastrzeżeniu FPL jest jednym z największych publicznie obserwowalnych zbiorów powtarzalnych decyzji alokacyjnych. Każdy z milionów uczestników podejmuje w sezonie 38 cykli decyzji (jedna kolejka to jeden cykl) według identycznych reguł. Taka skala pozwala traktować przeciętny wynik menedżerów jako empiryczną miarę „rynkowej” jakości decyzji intuicyjnych. Do tej miary w rozdziale 4 zostanie porównany model algorytmiczny.

Sport zawodowy od dawna służy jako naturalne laboratorium badań rynku pracy. L.M. Kahn wskazuje, że żadna inna branża nie udostępnia tak dokładnych danych o wydajności pracowników i decyzjach kadrowych⁴². FPL przenosi tę zaletę na poziom indywidualnego decydenta: dane o wydajności „pracowników” (zawodników) są publiczne, a wyniki decyzji „pracodawców” (menedżerów) są rejestrowane i porównywalne.

> **Przypisy do podrozdziału 2.1**
>
> ⁴⁰ D. Getty, H. Li, M. Yano, C. Gao, A.E. Hosoi, *Luck and the Law: Quantifying Chance in Fantasy Sports and Other Contests*, „SIAM Review” 2018, vol. 60, nr 4, s. 869–887.
>
> ⁴¹ Fantasy Premier League, oficjalny interfejs danych (pole *total\_players*), kopie archiwalne z 2 czerwca 2023, 2024, 2025 i 2026 r. w serwisie Internet Archive, np. https://web.archive.org/web/20260602000036/https://fantasy.premierleague.com/api/bootstrap-static/ \[dostęp: 11.11.2026\].
>
> ⁴² L.M. Kahn, *The Sports Business as a Labor Market Laboratory*, „Journal of Economic Perspectives” 2000, vol. 14, nr 3, s. 75–94.

## 2.2. Zasady FPL w sezonie 2026/27 jako system ograniczeń decyzyjnych

Zasady FPL można opisać jako zbiór ograniczeń nakładanych na decyzje menedżera oraz funkcję celu, względem której decyzje są oceniane. Takie ujęcie bezpośrednio przygotowuje formalizację problemu jako zadania programowania całkowitoliczbowego w rozdziale 3. Opis dotyczy zasad obowiązujących w sezonie 2026/27, według oficjalnych publikacji organizatora z lipca 2026 roku.

### 2.2.1. Ograniczenie budżetowe i struktura składu

Menedżer dysponuje początkowym budżetem 100,0 mln funtów, za który kompletuje skład 15 zawodników: 2 bramkarzy, 5 obrońców, 5 pomocników i 3 napastników. W składzie może być najwyżej 3 zawodników z jednego klubu Premier League⁴³. Ceny zawodników ustala organizator przed sezonem, a w trakcie sezonu zmieniają się one w zależności od popularności (szerzej w podrozdziale 2.2.4).

W każdej kolejce menedżer wybiera z 15 zawodników wyjściową jedenastkę. Musi ona obejmować jednego bramkarza, co najmniej trzech obrońców, co najmniej dwóch pomocników i co najmniej jednego napastnika. Punkty zdobywają tylko zawodnicy wyjściowi. Jeśli zawodnik wyjściowy nie zagra, zostaje automatycznie zastąpiony pierwszym grającym rezerwowym według kolejności na ławce, o ile nie narusza to zasad formacji⁴⁴.

Menedżer wyznacza także kapitana i wicekapitana. Kapitan zdobywa podwojoną liczbę punktów. Jeśli nie zagra, podwojenie przechodzi na wicekapitana⁴⁵. Wybór kapitana jest więc decyzją o koncentracji ryzyka: menedżer wskazuje jedno aktywo, którego wynik liczy się podwójnie.

### 2.2.2. Transfery i koszty transakcyjne

Przed rozpoczęciem sezonu transfery są nieograniczone i bezpłatne. Po terminie pierwszej kolejki menedżer otrzymuje jeden darmowy transfer na kolejkę. Niewykorzystane transfery przechodzą na kolejne kolejki, maksymalnie do pięciu. Każdy transfer ponad pulę darmowych kosztuje 4 punkty. Każdy transfer jest zamianą zawodnika na zawodnika tej samej pozycji, w granicach budżetu i limitu klubowego⁴⁶.

Mechanizm ten tworzy klasyczny problem kosztu transakcyjnego. Menedżer musi ocenić, czy oczekiwany przyrost punktów po zmianie przewyższa koszt 4 punktów. Musi też zdecydować, czy wykorzystać darmowy transfer teraz, czy zachować go na później, co jest decyzją o wartości opcji. W ujęciu z rozdziału 1 nadmierna liczba płatnych transferów jest przejawem nadmiernej pewności siebie, a ich brak przy wyraźnym pogorszeniu składu – efektu status quo (zob. podrozdział 1.3.3).

### 2.2.3. Funkcja celu: system punktacji

Wynik menedżera to suma punktów zdobytych przez jego zawodników wyjściowych we wszystkich kolejkach sezonu, pomniejszona o koszty transferów. Tabela 2.1 przedstawia system punktacji w sezonie 2026/27.

**Tabela 2.1.** System punktacji FPL w sezonie 2026/27

| Zdarzenie | Bramkarz | Obrońca | Pomocnik | Napastnik |
| --- | --- | --- | --- | --- |
| Występ do 60 min | 1 | 1 | 1 | 1 |
| Występ 60 min i więcej | 2 | 2 | 2 | 2 |
| Gol | 10 | 6 | 5 | 4 |
| Asysta | 3 | 3 | 3 | 3 |
| Czyste konto | 4 | 4 | 1 | – |
| Każde 2 stracone gole | −1 | −1 | – | – |
| Każde 3 obronione strzały | 1 | – | – | – |
| Obroniony rzut karny | 5 | – | – | – |
| Wkład defensywny (próg) | – | 2 (10 akcji) | 2 (12 akcji) | 2 (12 akcji) |
| Niewykorzystany rzut karny | −2 | −2 | −2 | −2 |
| Żółta / czerwona kartka | −1 / −3 | −1 / −3 | −1 / −3 | −1 / −3 |
| Gol samobójczy | −2 | −2 | −2 | −2 |
| Punkty bonusowe | 1–3 | 1–3 | 1–3 | 1–3 |

Źródło: opracowanie własne na podstawie: Premier League, *FPL basics explained: Scoring points*, 20.07.2026, https://www.premierleague.com/en/news/2174909 \[dostęp: 11.11.2026\]; Premier League, *How do players score defensive contribution points in Fantasy?*, 20.07.2026, https://www.premierleague.com/en/news/4361991 \[dostęp: 11.11.2026\].

System punktacji ma trzy cechy istotne dla modelowania. Po pierwsze, ta sama akcja ma różną wartość zależnie od pozycji. Gol obrońcy jest wart 6 punktów, a napastnika 4⁴⁷. Zawodnicy o podobnym profilu boiskowym, ale różnej klasyfikacji pozycyjnej, są więc różnie wyceniani. Organizator co sezon zmienia klasyfikację części zawodników; przed sezonem 2026/27 zmieniono ją u 11 osób⁴⁸.

Po drugie, punkty za wkład defensywny zostały wprowadzone w sezonie 2025/26 i utrzymane w 2026/27. Obrońca otrzymuje 2 punkty za co najmniej 10 wybić, bloków, przechwytów i odbiorów w meczu. Pomocnik i napastnik otrzymują 2 punkty za co najmniej 12 takich akcji, przy czym liczy się też odzyskanie piłki⁴⁹. Zmiana ta nagradza stałą pracę defensywną, której wcześniej system nie uwzględniał.

Po trzecie, punkty bonusowe (1–3 na mecz) są przyznawane na podstawie wskaźnika BPS (*Bonus Points System*), zbudowanego z wielu statystyk meczowych. W sezonie 2026/27 zmieniono go tak, by ograniczyć nakładanie się z punktami za wkład defensywny. Organizator przesunął też moment ostatecznego zatwierdzenia punktów na godzinę 9:00 czasu brytyjskiego dnia następującego po ostatnim meczu kolejki⁵⁰.

Z punktu widzenia modelowania funkcja celu jest silnie nieliniowa względem zdarzeń boiskowych (progi minut, progi akcji defensywnych, progi straconych goli). Rozkład punktów jest przy tym silnie prawoskośny: większość występów daje 1–3 punkty, a rzadkie występy z golem lub asystą – kilkanaście. Ta własność wpływa na wybór metryk ewaluacji w rozdziale 3.

### 2.2.4. Zmiany cen i wartość zespołu

Ceny zawodników są stałe do początku sezonu. Potem rosną lub spadają w zależności od tego, jak wielu menedżerów kupuje lub sprzedaje danego zawodnika. Menedżer zachowuje tylko połowę wzrostu ceny: z każdych 0,2 mln funtów wzrostu zyskuje 0,1 mln. Spadek ceny obciąża go natomiast w całości⁵¹.

Mechanizm ten ma dwie konsekwencje zarządcze. Po pierwsze, budżet nie jest stały, lecz zależy od wcześniejszych decyzji: wczesny zakup zawodnika, który zyska na popularności, zwiększa wartość zespołu. Po drugie, ceny reagują na zbiorowe zachowanie menedżerów, co tworzy warunki dla zachowań stadnych (zob. podrozdział 1.3.3). Od sezonu 2026/27 organizator sam publikuje przewidywania zmian cen⁵², co dodatkowo upowszechnia informację o kierunku ruchów rynku.

### 2.2.5. Chipy jako decyzje strategiczne

W sezonie 2026/27 menedżer dysponuje czterema chipami: Wildcard, Free Hit, Triple Captain i Bench Boost. Każdy z nich można użyć raz w każdej połowie sezonu, łącznie 8 razy. Chipy z pierwszej połowy trzeba wykorzystać przed terminem 19. kolejki (2 stycznia 2027 r.) i nie przechodzą one na drugą połowę. W jednej kolejce można użyć tylko jednego chipu⁵³. Tabela 2.2 przedstawia ich działanie i interpretację zarządczą.

**Tabela 2.2.** Chipy FPL w sezonie 2026/27 i ich interpretacja zarządcza

| Chip | Działanie | Interpretacja zarządcza |
| --- | --- | --- |
| Wildcard | nieograniczone, trwałe transfery w danej kolejce | restrukturyzacja: gruntowna przebudowa zasobów bez kosztów transakcyjnych |
| Free Hit | nieograniczone transfery na jedną kolejkę, potem powrót poprzedniego składu | zasoby tymczasowe: jednorazowe wzmocnienie na okres szczytowego zapotrzebowania |
| Triple Captain | kapitan zdobywa potrójną, a nie podwójną liczbę punktów | koncentracja ryzyka na jednym aktywie w sprzyjających warunkach |
| Bench Boost | punkty rezerwowych wliczają się do wyniku | pełne wykorzystanie posiadanych zasobów w jednym okresie |

Źródło: opracowanie własne na podstawie: Premier League, *What’s happening with FPL chips in 2026/27*, op. cit.

Chipy są zasobem rzadkim i nieodnawialnym w obrębie połowy sezonu. Decyzja o ich użyciu wymaga porównania korzyści dziś z wartością zachowania chipu na lepszą okazję w przyszłości. Jest to typowy problem decyzji nieodwracalnej, w której opłaca się czekać, dopóki niepewność nie zmaleje. W podstawowej wersji modelu przedstawionej w rozdziale 3 chipy pominięto, co jest jednym z ograniczeń badania.

### 2.2.6. Synteza: problem decyzyjny menedżera FPL

Tabela 2.3 zestawia zasady gry w języku teorii decyzji. To zestawienie stanowi most między opisem środowiska a formalnym modelem z rozdziału 3.

**Tabela 2.3.** Elementy problemu decyzyjnego menedżera FPL

| Element problemu | Odpowiednik w FPL | Charakter |
| --- | --- | --- |
| Zmienne decyzyjne | skład, wyjściowa XI, kapitan, transfery, chipy | binarne (wybrany / niewybrany) |
| Funkcja celu | suma punktów w sezonie minus koszty transferów | addytywna w czasie |
| Ograniczenia twarde | budżet, skład 2-5-5-3, limit 3 z klubu, formacja XI, 1 chip na kolejkę | liniowe |
| Ograniczenia międzyokresowe | bank transferów (maks. 5), dostępność chipów w połowie sezonu, wartość sprzedaży | dynamiczne |
| Źródła niepewności | minuty gry, gole, asysty, kontuzje, rotacja | stochastyczne |
| Horyzont | 38 kolejek | skończony, wieloetapowy |

Źródło: opracowanie własne.

> **Przypisy do podrozdziału 2.2**
>
> ⁴³ Premier League, *FPL basics explained: How to pick a squad*, 20.07.2026, https://www.premierleague.com/en/news/2174419 \[dostęp: 11.11.2026\].
>
> ⁴⁴ Premier League, *FPL basics explained: Managing your team*, 20.07.2026, https://www.premierleague.com/en/news/2174899 \[dostęp: 11.11.2026\].
>
> ⁴⁵ Tamże.
>
> ⁴⁶ Premier League, *FPL basics explained: How to make transfers*, 20.07.2026, https://www.premierleague.com/en/news/2174907 \[dostęp: 11.11.2026\].
>
> ⁴⁷ Premier League, *FPL basics explained: Scoring points*, op. cit.
>
> ⁴⁸ Premier League, *All you need to know about changes to FPL for 2026/27*, 31.07.2026, https://www.premierleague.com/en/news/4679873 \[dostęp: 11.11.2026\].
>
> ⁴⁹ Premier League, *How do players score defensive contribution points in Fantasy?*, op. cit.
>
> ⁵⁰ Premier League, *All you need to know about changes to FPL for 2026/27*, op. cit.
>
> ⁵¹ Premier League, *FPL basics explained: How to make transfers*, op. cit.
>
> ⁵² Premier League, *All you need to know about changes to FPL for 2026/27*, op. cit.
>
> ⁵³ Premier League, *What’s happening with FPL chips in 2026/27*, 20.07.2026, https://www.premierleague.com/en/news/4679879 \[dostęp: 11.11.2026\].

## 2.3. FPL jako model zarządzania kapitałem ludzkim

### 2.3.1. Kapitał ludzki i jego zarządzanie

Koncepcję kapitału ludzkiego spopularyzował G.S. Becker. Rozumiał on kapitał ludzki jako wiedzę, umiejętności i zdolności pracowników, które zwiększają ich produktywność i podobnie jak kapitał rzeczowy przynoszą zwrot w czasie⁵⁴. Z tej perspektywy pracownik jest dla organizacji źródłem przyszłych korzyści, a decyzje kadrowe są decyzjami inwestycyjnymi.

W polskiej literaturze zarządzanie zasobami ludzkimi (ZZL) opisuje się jako zespół powiązanych procesów. Obejmuje on m.in. planowanie zatrudnienia, pozyskiwanie i dobór pracowników, ocenianie, wynagradzanie i rozwój, a także derekrutację, czyli rozstawanie się z pracownikami. Procesy te mają wspólny cel: zapewnienie organizacji odpowiedniej liczby pracowników o odpowiednich kompetencjach, we właściwym miejscu i czasie, przy akceptowalnych kosztach⁵⁵.

### 2.3.2. Odpowiedniości między FPL a zarządzaniem zasobami ludzkimi

Mechanika FPL odwzorowuje znaczną część tych procesów. Tabela 2.4 zestawia je z zasadami gry opisanymi w podrozdziale 2.2.

**Tabela 2.4.** Procesy zarządzania zasobami ludzkimi a mechanika FPL

| Proces ZZL | Odpowiednik w FPL | Mechanizm w zasadach gry |
| --- | --- | --- |
| Planowanie zatrudnienia | plan składu i transferów na kilka kolejek | bank transferów, terminarz |
| Struktura stanowisk | skład 2-5-5-3 i formacja wyjściowej XI | sztywne limity pozycyjne |
| Pozyskiwanie i dobór | zakup zawodnika (transfer do zespołu) | 1 darmowy transfer na kolejkę |
| Derekrutacja | sprzedaż zawodnika | utrata połowy wzrostu ceny |
| Wynagradzanie (koszt pracownika) | cena zawodnika | zmienna, zależna od popytu |
| Ocena wydajności | punkty zdobyte w kolejce | system punktacji |
| Dostępność i absencja | kontuzje, zawieszenia, rotacja w klubie | automatyczne zmiany, brak punktów za brak występu |
| Rezerwa kadrowa | ławka rezerwowych | kolejność zmian, chip Bench Boost |
| Zatrudnienie tymczasowe | jednorazowa wymiana składu | chip Free Hit |
| Restrukturyzacja | przebudowa całego składu | chip Wildcard |
| Kluczowy pracownik | kapitan | podwojenie punktów |

Źródło: opracowanie własne na podstawie: A. Pocztowski, *Zarządzanie zasobami ludzkimi…*, op. cit. oraz zasad gry przedstawionych w podrozdziale 2.2.

Szczególnie trafne jest odwzorowanie problemu dostępności pracownika. W FPL zawodnik, który nie zagra, nie przynosi punktów, ale nadal zajmuje miejsce w składzie i część budżetu. To odpowiednik pracownika opłacanego w okresie absencji. Wynika z tego, że oczekiwana wartość zawodnika zależy od dwóch czynników: jego wydajności, gdy gra, oraz prawdopodobieństwa, że zagra. Ten drugi czynnik, określany w społeczności FPL jako oczekiwane minuty (*expected minutes*), jest przedmiotem jednej z hipotez pracy (zob. podrozdział 1.7.3).

Równie ważne jest odwzorowanie kosztu zmiany pracownika. W organizacjach wymiana pracownika pociąga za sobą koszty rekrutacji, wdrożenia i utraty wiedzy. W FPL koszty te mają postać jawną: 4 punkty za dodatkowy transfer i utratę połowy wzrostu ceny przy sprzedaży⁵⁶. Dzięki temu kompromis między stabilnością a elastycznością zatrudnienia można mierzyć w jednej jednostce – punktach.

Limit trzech zawodników z jednego klubu można interpretować jako wymuszoną dywersyfikację źródeł pozyskania. Odpowiada to ograniczaniu zależności od jednego dostawcy usług kadrowych lub jednej lokalizacji. Jednocześnie zawodnicy tego samego klubu mają skorelowane wyniki, np. bramkarz i obrońcy przy czystym koncie. Limit ogranicza więc ryzyko skorelowanych strat, do czego wrócono w podrozdziale 2.4.

### 2.3.3. Granice analogii

Analogia między FPL a zarządzaniem kapitałem ludzkim ma wyraźne granice, które trzeba jawnie wskazać.

1. **Brak wpływu na wydajność.** W organizacji menedżer wpływa na wyniki pracowników przez motywowanie, szkolenia i organizację pracy. G.S. Becker kładł nacisk właśnie na inwestycje w rozwój kapitału ludzkiego⁵⁷. Menedżer FPL nie ma takiego wpływu: wydajność zawodnika jest dla niego dana z zewnątrz. FPL modeluje więc zarządzanie *portfelem* kapitału ludzkiego, a nie jego rozwój.
2. **Brak relacji i reakcji pracownika.** Zawodnik nie reaguje na sprzedaż, wybór na kapitana ani pominięcie w składzie. W realnej organizacji decyzje kadrowe wpływają na morale, lojalność i rotację dobrowolną.
3. **Rynek bez ograniczeń podaży.** Dowolnego zawodnika może jednocześnie „zatrudniać” dowolna liczba menedżerów. Brakuje więc konkurencji o tych samych pracowników, typowej dla realnego rynku pracy.
4. **Uproszczona funkcja celu.** Organizacja realizuje wiele celów jednocześnie, a FPL – jeden: liczbę punktów.

Te ograniczenia nie podważają wartości modelu, lecz określają jego zakres. FPL jest trafnym modelem decyzji o *alokacji* ograniczonego budżetu między zasoby ludzkie o niepewnej wydajności. Nie jest natomiast modelem kierowania ludźmi. Wnioski z części empirycznej należy więc odnosić do pierwszej z tych klas problemów: planowania obsady, doboru zespołów projektowych czy alokacji pracowników do zadań.

> **Przypisy do podrozdziału 2.3**
>
> ⁵⁴ G.S. Becker, *Human Capital: A Theoretical and Empirical Analysis, with Special Reference to Education*, National Bureau of Economic Research, New York 1964, s. \[strona\].
>
> ⁵⁵ A. Pocztowski, *Zarządzanie zasobami ludzkimi. Strategie – procesy – metody*, Polskie Wydawnictwo Ekonomiczne, Warszawa 2008, s. \[strona\].
>
> ⁵⁶ Premier League, *FPL basics explained: How to make transfers*, op. cit.
>
> ⁵⁷ G.S. Becker, *Human Capital…*, op. cit., s. \[strona\].

## 2.4. FPL jako problem alokacji portfelowej i zarządzania ryzykiem względnym

### 2.4.1. Skład jako portfel aktywów

W rozdziale 1 przedstawiono analogię między zespołem FPL a portfelem inwestycyjnym (zob. podrozdział 1.4.2). H. Markowitz wykazał, że wartość aktywa należy oceniać przez jego wkład w cały portfel, a ryzyko portfela zależy od korelacji między aktywami⁵⁸. W FPL korelacje te mają wyraźną strukturę. Bramkarz i obrońcy tego samego klubu zdobywają punkty za czyste konto jednocześnie. Strzelec i asystent tej samej akcji zdobywają punkty razem. Zawodnicy drużyn grających przeciwko sobie mają natomiast wyniki skorelowane ujemnie.

Z perspektywy zarządzania ryzykiem menedżer ma więc do wyboru dwie strategie. Może świadomie łączyć zawodników skorelowanych dodatnio, co zwiększa wariancję wyniku i szansę na bardzo dobrą kolejkę. Może też dywersyfikować skład między wiele klubów, co stabilizuje wynik. Limit trzech zawodników z klubu ogranicza skalę pierwszej strategii.

### 2.4.2. Ryzyko bezwzględne i ryzyko względne

W FPL menedżer jest oceniany na dwa sposoby: przez bezwzględną liczbę punktów oraz przez pozycję w rankingu (ogólnym lub w lidze prywatnej). Te dwa kryteria nie zawsze prowadzą do tych samych decyzji. Pozycja w rankingu zależy nie od tego, ile punktów zdobędą zawodnicy menedżera, lecz od tego, ile zdobędą w porównaniu z zawodnikami rywali.

Do opisu tej zależności społeczność FPL używa dwóch pojęć. **Posiadanie** (*ownership*) to odsetek menedżerów mających danego zawodnika w składzie. Organizator publikuje tę wartość dla każdego zawodnika⁵⁹. **Efektywne posiadanie** (*effective ownership*, EO) uwzględnia dodatkowo, czy zawodnik gra w wyjściowej jedenastce i czy jest kapitanem. Dla zawodnika *i* w grupie *N* menedżerów można je zapisać jako:

```latex
EO_i = \frac{1}{N} \sum_{k=1}^{N} m_{ik}, \qquad m_{ik} \in \{0, 1, 2, 3\}
```

gdzie *mᵢₖ* to mnożnik punktów zawodnika *i* u menedżera *k*: 0 (brak w składzie lub na ławce), 1 (w wyjściowej XI), 2 (kapitan), 3 (kapitan z chipem Triple Captain). EO może więc przekraczać 100%.

Pojęcie EO pozwala zapisać wpływ zawodnika na pozycję względną menedżera. Jeśli zawodnik *i* zdobędzie *pᵢ* punktów, a menedżer ma go z mnożnikiem *mᵢ*, to przewaga menedżera nad przeciętnym rywalem zmienia się o:

```latex
\Delta_i = p_i \, (m_i - EO_i)
```

Z zależności tej wynikają trzy wnioski. Zawodnik o EO bliskim 100%, posiadany przez wszystkich, nie zmienia pozycji względnej, nawet jeśli zdobędzie wiele punktów. Brak takiego zawodnika jest ryzykowny, bo jego dobry wynik obniża pozycję menedżera. Wreszcie zawodnik o niskim EO, określany jako *differential*, daje dużą przewagę, jeśli zdobędzie wiele punktów, ale jest też bardziej ryzykowny.

### 2.4.3. Interpretacja zarządcza: zarządzanie aktywne a pasywne

Opisany mechanizm ma bliski odpowiednik w zarządzaniu aktywami. Menedżer, który wybiera zawodników o najwyższym EO, zbliża się do strategii pasywnej, czyli odwzorowania „indeksu rynkowego”. Ogranicza w ten sposób ryzyko odchylenia od średniej, ale rezygnuje z szansy na jej wyraźne przekroczenie. Menedżer wybierający zawodników o niskim EO prowadzi zarządzanie aktywne: odchyla się od rynku, licząc na lepszą ocenę wartości niż ocena większości.

W tym miejscu ujawnia się napięcie między zachowaniami stadnymi a racjonalnym zarządzaniem ryzykiem. Wybór popularnego zawodnika może wynikać z naśladowania innych (zob. podrozdział 1.3.3), ale może być też racjonalną decyzją ograniczającą ryzyko względne. Z samej obserwacji decyzji nie da się rozstrzygnąć, który z mechanizmów działa.

Na potrzeby niniejszej pracy przyjęto rozstrzygnięcie metodologiczne: model algorytmiczny maksymalizuje bezwzględną liczbę punktów i nie uwzględnia EO. Takie założenie ma dwa uzasadnienia. Po pierwsze, liczba punktów jest miarą jakości decyzji niezależną od zachowań innych menedżerów. Po drugie, porównanie modelu ze średnią rynkową pozwala ocenić, czy model jest lepszy od „indeksu”, bez dodatkowego założenia o celu menedżera. Ograniczeniem tego wyboru jest to, że model nie odzwierciedla strategii menedżerów walczących o pozycję w konkretnej lidze.

### 2.4.4. Punkty odniesienia dla oceny strategii

Środowisko FPL dostarcza naturalnego punktu odniesienia dla oceny strategii. Po każdej kolejce organizator publikuje średnią liczbę punktów wszystkich menedżerów. W rozdziale 4 przyjęto trzy poziomy odniesienia:

1. **średnia wszystkich menedżerów** – przybliżenie przeciętnej jakości decyzji intuicyjnych, czyli „indeks rynkowy”;
2. **prosta strategia heurystyczna** – reguła oparta na średniej punktów z ostatnich kolejek, pozwalająca oddzielić wartość złożonego modelu od wartości samej formalizacji decyzji (zob. podrozdział 1.3.4);
3. **strategia pasywna** – skład wybrany przed pierwszą kolejką i utrzymywany bez transferów, pozwalający ocenić wartość aktywnego zarządzania.

Taki układ odpowiada strukturze ocen funduszy inwestycyjnych, w których wynik funduszu porównuje się z indeksem rynku i z prostymi strategiami pasywnymi. Ograniczeniem jest brak historycznych danych o wynikach grup elitarnych (np. 10 tys. najlepszych menedżerów) w poszczególnych kolejkach, przez co porównanie z najlepszymi uczestnikami nie było możliwe.

> **Przypisy do podrozdziału 2.4**
>
> ⁵⁸ H. Markowitz, *Portfolio Selection*, op. cit.
>
> ⁵⁹ Premier League, *All you need to know about changes to FPL for 2026/27*, op. cit.

## 2.5. Dane dostępne w środowisku FPL i ich jakość

Wartość FPL jako środowiska badawczego wynika w dużej mierze z dostępności danych. Tabela 2.5 przedstawia źródła wykorzystane w pracy.

**Tabela 2.5.** Źródła danych wykorzystane w badaniu

| Źródło | Zakres | Zastosowanie w pracy |
| --- | --- | --- |
| Oficjalny interfejs danych FPL | bieżący sezon: zawodnicy, ceny, posiadanie, terminarz z oceną trudności (FDR), średni wynik menedżerów w kolejce | dane sezonu 2026/27, punkt odniesienia dla bieżącego sezonu |
| Otwarte repozytorium archiwalnych danych FPL | sezony 2022/23–2025/26 na poziomie zawodnika i kolejki: punkty, minuty, gole, asysty, metryki oczekiwane, cena, posiadanie | uczenie i testowanie modelu |
| Archiwalne kopie interfejsu danych FPL (Internet Archive) | średni wynik menedżerów w każdej kolejce sezonów 2022/23–2025/26 | punkt odniesienia dla sezonów historycznych |

Źródło: opracowanie własne.

### 2.5.1. Oficjalny interfejs danych FPL

Organizator gry udostępnia dane przez publiczny interfejs programistyczny (API), który nie ma oficjalnej dokumentacji⁶⁰. Interfejs zwraca m.in. pełną listę zawodników z cenami i posiadaniem, terminarz z oceną trudności meczu w skali 1–5 (*Fixture Difficulty Rating*, FDR) oraz wyniki zawodników w poszczególnych kolejkach. Dla każdej zakończonej kolejki dostępny jest także średni wynik wszystkich menedżerów, który pełni w pracy rolę punktu odniesienia (zob. podrozdział 2.4.4).

Dane z interfejsu mają dwa ograniczenia. Po pierwsze, brak dokumentacji oznacza, że struktura danych może się zmienić między sezonami. Po drugie, interfejs pokazuje wyłącznie stan bieżącego sezonu. Dane z sezonów zakończonych nie są w nim dostępne i trzeba je pozyskać z innych źródeł.

### 2.5.2. Dane historyczne

Do uczenia i testowania modelu wykorzystano otwarte repozytorium archiwalnych danych FPL⁶¹. Zawiera ono dane z kolejnych sezonów na poziomie zawodnika i kolejki: zdobyte punkty, minuty, gole, asysty, punkty bonusowe, cenę i liczbę transferów. Od sezonu 2022/23 obejmuje także oficjalne metryki oczekiwane (xG, xA) publikowane przez FPL. Z tego powodu w badaniu wykorzystano sezony od 2022/23 do 2025/26. Repozytorium jest tworzone przez społeczność, a nie przez organizatora, dlatego jego kompletność i spójność zweryfikowano przed użyciem (rozdział 3).

Weryfikacja ta miała istotny skutek. W danych historycznych znajduje się kolumna *xP*, opisywana jako liczba punktów oczekiwanych wyznaczona przez FPL. Analiza wykazała, że wartości w tej kolumnie są silnie powiązane z wynikiem kolejki, której dotyczą, a więc zawierają informację niedostępną przed meczem. W sezonie 2025/26 kolumna jest ponadto pusta w 27 z 38 kolejek. Z obu powodów kolumny tej nie wykorzystano ani jako zmiennej wejściowej, ani jako punktu odniesienia. Szczegóły tej analizy przedstawiono w rozdziale 3.

### 2.5.3. Dane o średnich wynikach menedżerów

Porównanie modelu z decyzjami menedżerów wymaga średniego wyniku wszystkich uczestników w każdej kolejce. Dla sezonów zakończonych danych tych nie ma ani w interfejsie FPL, ani w repozytorium danych historycznych. Odtworzono je z kopii odpowiedzi interfejsu zarchiwizowanych po zakończeniu każdego sezonu w serwisie Internet Archive⁶². Suma średnich wyników z 38 kolejek wyniosła 2026 punktów w sezonie 2022/23, 2003 punkty w sezonie 2023/24, 2008 punktów w sezonie 2024/25 i 1895 punktów w sezonie 2025/26.

### 2.5.4. Ocena jakości danych

Z perspektywy metodologicznej dane FPL mają trzy zalety: są kompletne dla całej populacji zawodników, mierzone według stałych reguł i dostępne bez kosztów. Mają też trzy słabości: brak oficjalnej dokumentacji, zmiany zasad punktacji między sezonami oraz brak danych o pojedynczych decyzjach menedżerów w skali całej populacji.

Zmiany zasad wymagają szczególnej ostrożności. Przykładem jest wprowadzenie punktów za wkład defensywny w sezonie 2025/26⁶³. Model uczony na danych sprzed tej zmiany nie „wie”, że obrońcy i defensywni pomocnicy zdobywają punkty w nowy sposób. Dane sprzed sezonu 2025/26 nie zawierają statystyk potrzebnych do przeliczenia dawnych wyników według nowych zasad. Dlatego sezon 2025/26 potraktowano jako osobny test odporności modelu na zmianę reguł, a wyniki przedstawiono w rozdziale 4 z podziałem na sezony.

> **Przypisy do podrozdziału 2.5**
>
> ⁶⁰ Fantasy Premier League, publiczny interfejs danych, https://fantasy.premierleague.com/api/bootstrap-static/ \[dostęp: 11.11.2026\].
>
> ⁶¹ V. Anand, *Fantasy-Premier-League* \[repozytorium danych\], https://github.com/vaastav/Fantasy-Premier-League \[dostęp: 11.11.2026\].
>
> ⁶² Kopie odpowiedzi interfejsu danych FPL z 2 czerwca 2023, 2024, 2025 i 2026 r., Internet Archive, np. https://web.archive.org/web/20250602000010/https://fantasy.premierleague.com/api/bootstrap-static/ \[dostęp: 11.11.2026\].
>
> ⁶³ Premier League, *How do players score defensive contribution points in Fantasy?*, op. cit.

## 2.6. Podsumowanie: FPL jako model problemu zarządczego

Przeprowadzona analiza pozwala ocenić FPL jako środowisko badawcze dla problematyki pracy. Tabela 2.6 zestawia jego główne zalety i ograniczenia.

**Tabela 2.6.** Zalety i ograniczenia FPL jako modelu decyzji menedżerskich

| Zalety | Ograniczenia |
| --- | --- |
| identyczne zasoby i reguły dla wszystkich decydentów (2.2) | brak wpływu menedżera na wydajność „pracowników” (2.3.3) |
| jednoznaczna, publiczna miara wyniku (2.2.3) | jedna funkcja celu zamiast wielu celów organizacji (2.3.3) |
| koszty transakcyjne i ograniczenia wyrażone jawnie (2.2.2) | brak konkurencji o tych samych zawodników (2.3.3) |
| punkt odniesienia oparty na milionach decyzji (2.4.4) | wysoka losowość wyników w krótkim okresie (2.1) |
| dostępność danych historycznych i bieżących (2.5) | zmiany zasad między sezonami (2.5.4) |
| możliwość testów bez realnych kosztów (2.1) | dwa kryteria oceny: punkty i pozycja względna (2.4.2) |

Źródło: opracowanie własne.

Z zestawienia wynika, że FPL jest trafnym modelem jednej, dobrze określonej klasy problemów zarządczych. Są to wielookresowe decyzje o alokacji ograniczonego budżetu między zasoby o niepewnej wydajności, przy jawnych kosztach zmian. Odpowiada to takim problemom jak planowanie obsady, dobór zespołów projektowych czy zarządzanie portfelem projektów. FPL nie jest natomiast modelem kierowania ludźmi ani rozwoju kompetencji pracowników.

Rozdział pokazał także, że zasady gry dają się zapisać jako zbiór zmiennych decyzyjnych, funkcji celu i ograniczeń (tabela 2.3). Jest to warunek konieczny, aby problem menedżera FPL rozwiązać metodami optymalizacji matematycznej. Rozdział 3 przedstawia formalny model, który łączy predykcję punktów zawodników z optymalizacją składu i transferów w horyzoncie kroczącym.

## Bibliografia (pozycje wykorzystane w rozdziale 2)

Układ alfabetyczny, z podziałem na publikacje naukowe i źródła internetowe. W gotowej pracy pozycje z wszystkich rozdziałów tworzą jedną bibliografię na końcu.

### Publikacje naukowe

Becker G.S., *Human Capital: A Theoretical and Empirical Analysis, with Special Reference to Education*, National Bureau of Economic Research, New York 1964.

Getty D., Li H., Yano M., Gao C., Hosoi A.E., *Luck and the Law: Quantifying Chance in Fantasy Sports and Other Contests*, „SIAM Review” 2018, vol. 60, nr 4, s. 869–887.

Kahn L.M., *The Sports Business as a Labor Market Laboratory*, „Journal of Economic Perspectives” 2000, vol. 14, nr 3, s. 75–94.

Markowitz H., *Portfolio Selection*, „The Journal of Finance” 1952, vol. 7, nr 1, s. 77–91.

Pocztowski A., *Zarządzanie zasobami ludzkimi. Strategie – procesy – metody*, Polskie Wydawnictwo Ekonomiczne, Warszawa 2008.

### Źródła internetowe i zbiory danych

Anand V., *Fantasy-Premier-League* \[repozytorium danych\], https://github.com/vaastav/Fantasy-Premier-League \[dostęp: 11.11.2026\].

Fantasy Premier League, publiczny interfejs danych, https://fantasy.premierleague.com/api/bootstrap-static/ \[dostęp: 11.11.2026\].

Internet Archive, kopie odpowiedzi interfejsu danych FPL z 2 czerwca 2023, 2024, 2025 i 2026 r., https://web.archive.org/web/20250602000010/https://fantasy.premierleague.com/api/bootstrap-static/ \[dostęp: 11.11.2026\].

Premier League, *All you need to know about changes to FPL for 2026/27*, 31.07.2026, https://www.premierleague.com/en/news/4679873 \[dostęp: 11.11.2026\].

Premier League, *FPL basics explained: How to make transfers*, 20.07.2026, https://www.premierleague.com/en/news/2174907 \[dostęp: 11.11.2026\].

Premier League, *FPL basics explained: How to pick a squad*, 20.07.2026, https://www.premierleague.com/en/news/2174419 \[dostęp: 11.11.2026\].

Premier League, *FPL basics explained: Managing your team*, 20.07.2026, https://www.premierleague.com/en/news/2174899 \[dostęp: 11.11.2026\].

Premier League, *FPL basics explained: Scoring points*, 20.07.2026, https://www.premierleague.com/en/news/2174909 \[dostęp: 11.11.2026\].

Premier League, *How do players score defensive contribution points in Fantasy?*, 20.07.2026, https://www.premierleague.com/en/news/4361991 \[dostęp: 11.11.2026\].

Premier League, *What’s happening with FPL chips in 2026/27*, 20.07.2026, https://www.premierleague.com/en/news/4679879 \[dostęp: 11.11.2026\].
