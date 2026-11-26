# Rozdział 1. Teoretyczne aspekty podejmowania decyzji w nowoczesnym zarządzaniu

Nov 11, 2026 · @tymek

> **Uwaga robocza (usunąć przed złożeniem pracy).** Cytowanie w systemie oksfordzkim zgodnie z zasadami dyplomowania WZ UW. Numer w indeksie górnym odsyła do przypisu, który w tym dokumencie stoi na końcu podrozdziału, a w Wordzie trafi na dół strony. Oznaczenie „s. \[strona\]” trzeba uzupełnić numerem strony po sprawdzeniu źródła. W gotowej pracy numeracja przypisów jest ciągła w całym tekście, a bibliografia wspólna i alfabetyczna.

## Wprowadzenie

Celem rozdziału jest zbudowanie ramy teoretycznej, w której można osadzić pytanie badawcze pracy: czy i w jakim stopniu algorytmy predykcyjne poprawiają jakość decyzji menedżerskich podejmowanych w warunkach niepewności i sztywnych ograniczeń zasobowych. Rozdział nie ma charakteru encyklopedycznego przeglądu teorii decyzji. Jego zadaniem jest wyprowadzenie z literatury tych pojęć i mechanizmów, które w dalszej części pracy zostaną przełożone na konkretne zmienne, modele i miary efektywności.

Wywód przebiega od ogółu do szczegółu. Punktem wyjścia jest pojęcie decyzji menedżerskiej i modele procesu decyzyjnego (podrozdział 1.1). Następnie omówiono przejście od klasycznego, normatywnego modelu racjonalności do koncepcji racjonalności ograniczonej H.A. Simona (1.2) oraz dorobek nurtu heurystyk i błędów poznawczych, zapoczątkowanego przez D. Kahnemana i A. Tversky’ego (1.3). Kolejny podrozdział dotyczy decyzji podejmowanych w warunkach ryzyka, niepewności i ograniczonych zasobów, ze szczególnym uwzględnieniem teorii portfela H. Markowitza i problemów alokacyjnych formułowanych w języku badań operacyjnych (1.4).

Druga część rozdziału przenosi rozważania na grunt współczesnego zarządzania opartego na danych. Omówiono w niej ewolucję systemów wspomagania decyzji (DSS), koncepcję organizacji konkurującej analityką oraz spór o relację między oceną ekspercką a predykcją statystyczną, w tym zjawisko awersji do algorytmów (1.5). Podrozdział 1.6 uzasadnia, dlaczego sport, a w szczególności gry typu fantasy, stanowią wartościowe laboratorium badań nad decyzjami menedżerskimi. Rozdział zamyka synteza, w której wskazano lukę badawczą i powiązano ją z hipotezami weryfikowanymi w części empirycznej (1.7).

Na tle tak zarysowanej teorii gra Fantasy Premier League (FPL) jawi się nie jako rozrywka, lecz jako kontrolowane środowisko quasi-eksperymentalne. Menedżer zespołu FPL alokuje ograniczony budżet między aktywa o niepewnej przyszłej stopie zwrotu, działa pod presją czasu i informacji o zmiennej jakości, a skutki jego decyzji są mierzalne, porównywalne i publicznie dostępne dla milionów uczestników. Szczegółową charakterystykę tego środowiska zawiera rozdział 2.

## 1.1. Decyzja menedżerska – istota, klasyfikacje i proces decyzyjny

### 1.1.1. Pojęcie decyzji w naukach o zarządzaniu

Podejmowanie decyzji uznawane jest za rdzeń pracy menedżerskiej. H.A. Simon posunął się do stwierdzenia, że zarządzanie jest w istocie tożsame z podejmowaniem decyzji, a klasyczne funkcje kierownicze – planowanie, organizowanie, motywowanie i kontrola – sprowadzają się do sekwencji wyborów¹. Decyzję definiuje się jako świadomy wybór jednego z co najmniej dwóch możliwych wariantów działania, dokonany w celu osiągnięcia określonego stanu rzeczy. Definicja ta zawiera trzy elementy: istnienie zbioru alternatyw, istnienie celu (kryterium oceny) oraz świadomy, nielosowy charakter wyboru.

Decyzja menedżerska różni się od decyzji indywidualnej przede wszystkim kontekstem organizacyjnym. Jej skutki dotyczą zasobów, które nie należą wyłącznie do decydenta, a jej trafność ocenia się względem celów organizacji, a nie preferencji osobistych. Menedżer działa ponadto pod presją czasu i przy niepełnej informacji, co jest jednym z argumentów na rzecz narzędzi wspomagających decyzje.

### 1.1.2. Klasyfikacje decyzji

Literatura proponuje wiele kryteriów podziału decyzji. Dla niniejszej pracy szczególnie istotne są cztery z nich, zestawione w tabeli 1.1.

**Tabela 1.1.** Wybrane klasyfikacje decyzji menedżerskich i ich odniesienie do środowiska FPL

| Kryterium | Typy decyzji | Autor klasyfikacji | Odpowiednik w FPL |
| --- | --- | --- | --- |
| Stopień powtarzalności i ustrukturyzowania | programowalne – nieprogramowalne | H.A. Simon | wybór kapitana (powtarzalny, cotygodniowy) a użycie chipu Wildcard (rzadkie, słabo ustrukturyzowane) |
| Szczebel i horyzont czasowy | operacyjne – taktyczne – strategiczne | G.A. Gorry, M.S. Scott Morton | skład na kolejkę – plan transferów na kilka kolejek – strategia sezonowa (harmonogram chipów, struktura budżetu) |
| Stan wiedzy o konsekwencjach | w warunkach pewności – ryzyka – niepewności | F.H. Knight | liczba punktów zawodnika jest zmienną losową; część czynników (kontuzje, rotacja) ma charakter niepewności |
| Liczba kryteriów | jednokryterialne – wielokryterialne | – | maksymalizacja punktów a kompromis między oczekiwaną wartością, ryzykiem i wartością zespołu |

Źródło: opracowanie własne na podstawie: H.A. Simon, *The New Science of Management Decision*, op. cit.; G.A. Gorry, M.S. Scott Morton, *A Framework for Management Information Systems*, „Sloan Management Review” 1971, vol. 13, nr 1, s. 55–70; F.H. Knight, *Risk, Uncertainty and Profit*, Houghton Mifflin, Boston 1921.

Szczególne znaczenie ma rozróżnienie na decyzje programowalne i nieprogramowalne. Decyzje programowalne są powtarzalne i rutynowe, a organizacja wypracowała dla nich procedurę. Decyzje nieprogramowalne są nowe, słabo ustrukturyzowane i wymagają osądu. Simon zauważył, że rozwój technik ilościowych i komputerów systematycznie przesuwa granicę między tymi kategoriami: problemy, które wczoraj wymagały intuicji, dziś można rozwiązać algorytmicznie². Teza ta jest intelektualnym fundamentem niniejszej pracy, która bada, na ile decyzje zarządcze w FPL – tradycyjnie podejmowane intuicyjnie – da się „programować” za pomocą modeli predykcyjnych i optymalizacyjnych.

### 1.1.3. Modele procesu decyzyjnego

Najbardziej wpływowym opisem procesu decyzyjnego pozostaje model Simona, wyróżniający fazę rozpoznania (*intelligence*), projektowania (*design*) i wyboru (*choice*)³. W fazie rozpoznania decydent identyfikuje problem i gromadzi informacje. W fazie projektowania konstruuje i analizuje warianty działania. W fazie wyboru wskazuje wariant najlepszy względem przyjętego kryterium. W literaturze model ten uzupełnia się o fazę czwartą – przeglądu (*review*), czyli ocenę skutków decyzji i uczenie się na nich.

Model ten pozwala precyzyjnie wskazać, w której fazie procesu działa narzędzie algorytmiczne. Tabela 1.2 przedstawia to przyporządkowanie dla cotygodniowego cyklu decyzyjnego menedżera FPL.

**Tabela 1.2.** Fazy procesu decyzyjnego według H.A. Simona a cykl decyzyjny menedżera FPL

| Faza | Zadanie menedżera FPL | Wsparcie algorytmiczne |
| --- | --- | --- |
| Rozpoznanie | ocena formy zawodników, kontuzji, terminarza | agregacja danych, wskaźniki xG/xA, oczekiwane minuty |
| Projektowanie | wygenerowanie wariantów transferów i składu | model predykcyjny punktów dla każdego zawodnika |
| Wybór | wskazanie składu, kapitana, transferów | optymalizacja całkowitoliczbowa (MILP) |
| Przegląd | ocena wyniku kolejki, korekta strategii | ponowne uczenie modelu na nowych danych (*walk-forward*) |

Źródło: opracowanie własne na podstawie: H.A. Simon, *The New Science of Management Decision*, op. cit.

Model Simona bywa krytykowany za nadmierną linearność. H. Mintzberg, D. Raisinghani i A. Théorêt, analizując 25 rzeczywistych procesów decyzji strategicznych, wykazali, że fazy przeplatają się, a procesy są wielokrotnie przerywane i zapętlane. Decydenci wracają do wcześniejszych etapów w odpowiedzi na nowe informacje⁴. Ten iteracyjny charakter jest w FPL wyraźnie widoczny: informacja o kontuzji ujawniona w piątek może unieważnić transfer zaplanowany we wtorek. Dlatego w części empirycznej zastosowano podejście horyzontu kroczącego (*rolling horizon*), w którym plan jest rewidowany po każdej kolejce. Jest to operacyjne odwzorowanie cyklicznego modelu decyzyjnego.

> **Przypisy do podrozdziału 1.1**
>
> ¹ H.A. Simon, *The New Science of Management Decision*, Harper & Row, New York 1960, s. \[strona\].
>
> ² Tamże, s. \[strona\].
>
> ³ Tamże, s. \[strona\].
>
> ⁴ H. Mintzberg, D. Raisinghani, A. Théorêt, *The Structure of “Unstructured” Decision Processes*, „Administrative Science Quarterly” 1976, vol. 21, nr 2, s. 246–275.

## 1.2. Od racjonalności klasycznej do racjonalności ograniczonej

### 1.2.1. Normatywny model racjonalnego wyboru

Klasyczna ekonomia i wyrastająca z niej normatywna teoria decyzji opierają się na modelu *homo oeconomicus* – podmiotu, który ma pełną informację o wariantach, zna ich konsekwencje, ma spójne i stabilne preferencje oraz nieograniczone zdolności obliczeniowe. Formalnym zwieńczeniem tego podejścia jest teoria użyteczności oczekiwanej J. von Neumanna i O. Morgensterna. Wykazali oni, że jeśli preferencje decydenta spełniają określone aksjomaty (zupełności, przechodniości, ciągłości i niezależności), to jego wybory można opisać jako maksymalizację wartości oczekiwanej pewnej funkcji użyteczności⁵.

W najprostszej postaci racjonalny decydent wybiera wariant *a* ze zbioru dostępnych działań *A*, maksymalizując użyteczność oczekiwaną:

```latex
a^{*} = \arg\max_{a \in A} \; \mathbb{E}\left[ U(a) \right] = \arg\max_{a \in A} \sum_{s \in S} p(s)\, U(a, s)
```

gdzie *S* oznacza zbiór możliwych stanów świata, *p(s)* – prawdopodobieństwo stanu *s*, a *U(a, s)* – użyteczność konsekwencji wyboru *a* w stanie *s*. Model ten ma charakter normatywny: nie opisuje, jak ludzie faktycznie decydują, lecz jak powinni decydować, by ich wybory były wewnętrznie spójne. Jest on zarazem matematycznym fundamentem badań operacyjnych, w tym modelu z rozdziału 3, w którym funkcją celu jest maksymalizacja oczekiwanej sumy punktów.

### 1.2.2. Koncepcja racjonalności ograniczonej H.A. Simona

Krytykę modelu klasycznego najpełniej sformułował H.A. Simon, laureat Nagrody Nobla w dziedzinie ekonomii z 1978 roku. W artykule *A Behavioral Model of Rational Choice* zaproponował model, w którym racjonalność decydenta jest ograniczona (*bounded rationality*)⁶. Ograniczenia te mają trzy źródła:

1. **ograniczenia informacyjne** – decydent nie zna wszystkich wariantów ani ich konsekwencji, a pozyskanie informacji jest kosztowne;
2. **ograniczenia poznawcze** – zdolność przetwarzania informacji jest skończona, co uniemożliwia porównanie wszystkich kombinacji wariantów;
3. **ograniczenia czasowe** – decyzja musi zapaść w określonym terminie, zanim możliwa byłaby pełna analiza.

W odpowiedzi na te ograniczenia decydent nie optymalizuje, lecz poszukuje rozwiązania zadowalającego. Strategię tę określa się za Simonem terminem *satisficing* (od *satisfy* i *suffice*). Decydent ustala poziom aspiracji i akceptuje pierwszy wariant, który go spełnia. Poziom aspiracji jest przy tym korygowany w zależności od tego, jak łatwo znaleźć satysfakcjonujące rozwiązania⁷.

### 1.2.3. Racjonalność ograniczona a złożoność problemu FPL

Koncepcja Simona nabiera w FPL konkretnego, mierzalnego wymiaru. Menedżer wybiera 15 zawodników spośród około 700 dostępnych, przy jednoczesnym spełnieniu ograniczeń budżetowych, pozycyjnych i klubowych (szczegółowy opis zasad zawiera rozdział 2). Już sama liczba sposobów wyboru 15 elementów z 700, pomijając ograniczenia, wynosi:

```latex
\binom{700}{15} \approx 3{,}1 \times 10^{30}
```

Nawet jeśli ograniczenia redukują tę przestrzeń o wiele rzędów wielkości, pozostaje ona niemożliwa do przejrzenia przez człowieka. Problem komplikuje się w ujęciu wielookresowym: decyzja w kolejce *t* zmienia zbiór decyzji dostępnych w kolejkach *t*+1, *t*+2 itd. przez mechanizm transferów i zmian cen. Menedżer FPL jest więc modelowym przykładem decydenta o racjonalności ograniczonej. Nie może rozwiązać problemu optymalnie, więc stosuje uproszczenia: wybiera popularnych zawodników, kieruje się ostatnią formą, ogranicza rozważane warianty do kilkunastu nazwisk.

Racjonalności ograniczonej nie należy jednak utożsamiać z irracjonalnością. *Satisficing* jest strategią adaptacyjną – rozsądną odpowiedzią na realne ograniczenia. Z tej perspektywy narzędzia algorytmiczne nie „korygują irracjonalności” menedżera, lecz przesuwają granice jego racjonalności. Przejmują część ciężaru obliczeniowego i informacyjnego, co umożliwia przejście od *satisficing* do optymalizacji w obrębie dobrze zdefiniowanego modelu. Optymalizacja odbywa się jednak względem *modelu* rzeczywistości, a nie samej rzeczywistości. Uproszczenia, błędy predykcji i nieuwzględnione czynniki pozostają aktualne. Ta obserwacja ma kluczowe znaczenie dla hipotezy o nieliniowej relacji między trafnością predykcji a jakością decyzji (zob. podrozdziały 1.4.4 i 1.7).

> **Przypisy do podrozdziału 1.2**
>
> ⁵ J. von Neumann, O. Morgenstern, *Theory of Games and Economic Behavior*, Princeton University Press, Princeton 1944, s. \[strona\].
>
> ⁶ H.A. Simon, *A Behavioral Model of Rational Choice*, „The Quarterly Journal of Economics” 1955, vol. 69, nr 1, s. 99–118.
>
> ⁷ Tamże, s. \[strona\].

## 1.3. Heurystyki i błędy poznawcze w decyzjach menedżerskich

### 1.3.1. Program badań „heurystyki i błędy”

Koncepcja Simona miała w dużej mierze charakter teoretyczny. Empiryczne zbadanie tego, *jak* ograniczona racjonalność przejawia się w konkretnych osądach, stało się zadaniem programu badań D. Kahnemana i A. Tversky’ego. Autorzy wykazali, że w ocenach prawdopodobieństwa i wartości ludzie posługują się ograniczoną liczbą heurystyk – uproszczonych reguł wnioskowania, które zwykle są użyteczne, ale w określonych warunkach prowadzą do systematycznych błędów⁸. Kluczowe jest słowo *systematycznych*. Błędy te nie są losowym szumem, który znosi się w agregacie, lecz mają określony kierunek. Można je więc modelować i – co istotne dla niniejszej pracy – neutralizować narzędziami formalnymi.

Tversky i Kahneman opisali trzy podstawowe heurystyki⁹:

- **heurystykę reprezentatywności** – ocenę prawdopodobieństwa na podstawie podobieństwa do stereotypowego wzorca, prowadzącą m.in. do ignorowania prawdopodobieństw bazowych, niewrażliwości na wielkość próby oraz błędnego rozumienia regresji do średniej;
- **heurystykę dostępności** – ocenę częstości zdarzenia na podstawie łatwości, z jaką przykłady przychodzą na myśl; zdarzenia świeże i wyraziste są przeszacowywane;
- **heurystykę zakotwiczenia i dostosowania** – formułowanie oceny przez korektę wartości początkowej (kotwicy), przy czym korekta ta jest z reguły niewystarczająca.

Kilka lat później Kahneman i Tversky zaproponowali teorię perspektywy (*prospect theory*) jako opisową alternatywę dla teorii użyteczności oczekiwanej. Według niej ludzie oceniają wyniki względem punktu odniesienia, jako zyski i straty, a nie stany końcowe. Straty są odczuwane silniej niż równoważne zyski, a małe prawdopodobieństwa są przeważane w procesie decyzyjnym¹⁰.

### 1.3.2. Dwa systemy myślenia

Syntezę programu badań stanowi model dwóch systemów poznawczych. System 1 działa szybko, automatycznie, intuicyjnie i bez wysiłku. System 2 działa wolno, analitycznie i z wysiłkiem. Większość codziennych osądów generuje System 1, a System 2 jedynie je zatwierdza, często bez krytycznej weryfikacji¹¹. Błędy poznawcze powstają wtedy, gdy intuicyjna odpowiedź Systemu 1 jest błędna, a System 2 jej nie koryguje – z braku czasu, motywacji lub wiedzy.

W kategoriach tego modelu decyzje intuicyjne (*heuristic decision making*), stanowiące punkt odniesienia w części empirycznej pracy, to decyzje zdominowane przez System 1. Model algorytmiczny można natomiast interpretować jako zewnętrzną, sformalizowaną implementację Systemu 2. Wykonuje on analizę niezależnie od emocji, presji czasu czy medialnego szumu.

### 1.3.3. Błędy poznawcze istotne dla decyzji alokacyjnych

Z obszernego katalogu błędów poznawczych dla problematyki pracy szczególnie istotnych jest pięć. Zestawiono je w tabeli 1.3 wraz z ich przejawami w FPL i mechanizmem neutralizacji przez model algorytmiczny.

**Tabela 1.3.** Błędy poznawcze w decyzjach alokacyjnych i ich przejawy w FPL

| Błąd poznawczy | Istota | Autorzy | Przejaw w FPL | Mechanizm neutralizacji w modelu |
| --- | --- | --- | --- | --- |
| Efekt świeżości i niewrażliwość na wielkość próby | nadmierna waga kilku ostatnich obserwacji | A. Tversky, D. Kahneman | transfer zawodnika po jednym wysokim wyniku („pościg za punktami”) | cechy kroczące w oknach 3, 5 i 10 kolejek |
| Ignorowanie regresji do średniej | traktowanie wyników skrajnych jako trwałych | A. Tversky, D. Kahneman | skuteczność powyżej xG traktowana jako trwała umiejętność | metryki oczekiwane (xG, xA) zamiast zrealizowanych goli |
| Nadmierna pewność siebie | przeszacowanie trafności własnych prognoz, nadmierna aktywność | B.M. Barber, T. Odean | nadmierna liczba transferów, w tym płatnych (−4 pkt) | jawne koszty transferu w funkcji celu |
| Zachowania stadne | naśladowanie decyzji innych | A.V. Banerjee | masowe transfery do zawodników o rosnącym posiadaniu | model nie traktuje posiadania jako sygnału jakości |
| Efekt status quo | preferowanie braku zmiany | W. Samuelson, R. Zeckhauser | zwlekanie z transferami mimo pogorszenia terminarza | porównanie wszystkich wariantów w każdej kolejce |

Źródło: opracowanie własne na podstawie: A. Tversky, D. Kahneman, *Judgment under Uncertainty…*, op. cit.; B.M. Barber, T. Odean, *Trading Is Hazardous to Your Wealth: The Common Stock Investment Performance of Individual Investors*, „The Journal of Finance” 2000, vol. 55, nr 2, s. 773–806; A.V. Banerjee, *A Simple Model of Herd Behavior*, „The Quarterly Journal of Economics” 1992, vol. 107, nr 3, s. 797–817; W. Samuelson, R. Zeckhauser, *Status Quo Bias in Decision Making*, „Journal of Risk and Uncertainty” 1988, vol. 1, nr 1, s. 7–59.

Zestawienie trzeciego i ostatniego wiersza pokazuje, że błędy te działają w przeciwnych kierunkach. Nadmierna pewność prowadzi do zbyt częstych zmian, a efekt status quo – do zbyt rzadkich¹². B.M. Barber i T. Odean, analizując ponad 66 tysięcy rachunków inwestorów indywidualnych z lat 1991–1996, wykazali, że gospodarstwa domowe handlujące najczęściej osiągały stopy zwrotu wyraźnie niższe od rynku, głównie z powodu kosztów transakcyjnych¹³. Analogia z karami za dodatkowe transfery w FPL jest bezpośrednia. Model optymalizacyjny nie eliminuje transferów, lecz wycenia je jawnie i dopuszcza tylko wtedy, gdy oczekiwany przyrost punktów przewyższa koszt.

Równie istotne są zachowania stadne. W FPL informacja o posiadaniu (*ownership*) zawodnika jest publiczna, a zmiany cen zależą od salda transferów, co tworzy mechanizm samowzmacniający. A.V. Banerjee pokazał, że w takich warunkach racjonalne może być naśladowanie innych nawet wbrew własnej informacji, co prowadzi do zbiorowego błędu¹⁴. Jednocześnie w grach rankingowych zawodnik posiadany przez większość rywali chroni pozycję względną menedżera. Pojęcie *effective ownership* i jego znaczenie dla zarządzania ryzykiem względnym omówiono w rozdziale 2.

### 1.3.4. Krytyka nurtu: heurystyki jako narzędzia adaptacyjne

Program Kahnemana i Tversky’ego nie pozostał bez krytyki. G. Gigerenzer i W. Gaissmaier argumentują, że akcentowanie błędów daje jednostronny obraz poznania ludzkiego¹⁵. W ich ujęciu heurystyki są „szybkie i oszczędne” (*fast and frugal*). W środowiskach o wysokiej niepewności i małej liczbie obserwacji mogą dawać predykcje dokładniejsze niż złożone modele statystyczne. Mechanizmem tego zjawiska jest kompromis między obciążeniem a wariancją (*bias–variance trade-off*): prosta reguła ma większe obciążenie, ale mniejszą wariancję, więc w małych próbach mniej się przeucza¹⁶.

Spór ten ma dla niniejszej pracy znaczenie metodologiczne. Jeśli Gigerenzer ma rację, to w środowisku tak zaszumionym jak FPL – gdzie jeden rzut karny lub czerwona kartka zmienia wynik kolejki – proste reguły mogą dorównywać złożonym modelom uczenia maszynowego. Dlatego projekt badania obejmuje porównanie modelu złożonego (wzmacnianie gradientowe, *gradient boosting*) z prostą heurystyką bazową (średnią punktów z ostatnich pięciu kolejek). Przewaga modelu algorytmicznego nie jest więc założeniem, lecz hipotezą wymagającą weryfikacji.

Warto dodać jeszcze jedną własność algorytmów, ważną niezależnie od ich trafności. Przy tych samych danych zwracają one zawsze tę samą odpowiedź, podczas gdy ten sam człowiek może ocenić ten sam przypadek różnie w różnym czasie¹⁷. Spójność jest jednym z najsilniejszych argumentów na rzecz formalizacji decyzji powtarzalnych i stanowi pomost do rozważań o systemach wspomagania decyzji (zob. podrozdział 1.5).

> **Przypisy do podrozdziału 1.3**
>
> ⁸ A. Tversky, D. Kahneman, *Judgment under Uncertainty: Heuristics and Biases*, „Science” 1974, vol. 185, nr 4157, s. 1124–1131.
>
> ⁹ Tamże.
>
> ¹⁰ D. Kahneman, A. Tversky, *Prospect Theory: An Analysis of Decision under Risk*, „Econometrica” 1979, vol. 47, nr 2, s. 263–291.
>
> ¹¹ D. Kahneman, *Pułapki myślenia. O myśleniu szybkim i wolnym*, Media Rodzina, Poznań 2012, s. \[strona\].
>
> ¹² W. Samuelson, R. Zeckhauser, *Status Quo Bias…*, op. cit.
>
> ¹³ B.M. Barber, T. Odean, *Trading Is Hazardous to Your Wealth…*, op. cit.
>
> ¹⁴ A.V. Banerjee, *A Simple Model of Herd Behavior*, op. cit.
>
> ¹⁵ G. Gigerenzer, W. Gaissmaier, *Heuristic Decision Making*, „Annual Review of Psychology” 2011, vol. 62, s. 451–482.
>
> ¹⁶ Tamże.
>
> ¹⁷ D. Kahneman, *Pułapki myślenia…*, op. cit., s. \[strona\].

## 1.4. Decyzje w warunkach ryzyka, niepewności i ograniczeń zasobowych

### 1.4.1. Ryzyko a niepewność

Podstawowe rozróżnienie w tej dziedzinie wprowadził F.H. Knight. Ryzykiem nazwał sytuacje, w których możliwe wyniki i ich prawdopodobieństwa są znane lub dają się oszacować na podstawie częstości historycznych. Niepewnością nazwał sytuacje, w których rozkładu prawdopodobieństwa nie da się rzetelnie określić, bo zdarzenie jest unikatowe lub brak porównywalnych obserwacji¹⁸. Według Knighta źródłem zysku przedsiębiorcy jest właśnie zdolność działania w warunkach niepewności, a nie ryzyka¹⁹.

Decyzje menedżera FPL zawierają oba elementy. Liczba punktów zawodnika w meczu jest zmienną losową, której rozkład można szacować z danych historycznych. To obszar ryzyka, w którym modele statystyczne mają przewagę nad intuicją. Część czynników ma jednak charakter niepewności w sensie Knighta: zmiana trenera, transfer zimowy, nowa taktyka, kontuzja na rozgrzewce. Tu przewaga algorytmu jest mniej oczywista, a informacje jakościowe mogą mieć znaczenie. Rozróżnienie to uzasadnia model, w którym algorytm wspiera, a nie zastępuje decydenta.

### 1.4.2. Teoria portfela jako model alokacji zasobów

Najbardziej wpływowym formalnym modelem alokacji ograniczonego kapitału między aktywa o niepewnych stopach zwrotu jest teoria portfela H. Markowitza. Jej centralna teza głosi, że aktywów nie należy oceniać pojedynczo, lecz przez ich wkład w cały portfel, a portfel opisywać dwiema miarami: oczekiwaną stopą zwrotu i wariancją²⁰. Wariancja portfela zależy nie tylko od wariancji składników, ale też od ich kowariancji:

```latex
\mathbb{E}[R_p] = \sum_{i=1}^{n} w_i \, \mathbb{E}[R_i], \qquad \sigma_p^{2} = \sum_{i=1}^{n} \sum_{j=1}^{n} w_i \, w_j \, \sigma_{ij}
```

gdzie *wᵢ* oznacza udział aktywa *i* w portfelu, *E\[Rᵢ\]* – jego oczekiwaną stopę zwrotu, a *σᵢⱼ* – kowariancję stóp zwrotu aktywów *i* oraz *j*. Portfele efektywne to takie, które przy danym poziomie ryzyka oferują najwyższą oczekiwaną stopę zwrotu²¹.

Analogia między zespołem FPL a portfelem inwestycyjnym jest daleko idąca, choć nie pełna. Tabela 1.4 przedstawia odpowiedniości i różnice.

**Tabela 1.4.** Zespół FPL jako portfel aktywów – odpowiedniości i ograniczenia analogii

| Element teorii portfela | Odpowiednik w FPL | Uwagi |
| --- | --- | --- |
| Kapitał do alokacji | budżet 100 mln | wartość zespołu zmienia się wraz z cenami zawodników |
| Aktywo | zawodnik | aktywo niepodzielne: udział to 0 albo 1 |
| Stopa zwrotu | punkty zdobyte w kolejce | rozkład silnie prawoskośny |
| Kowariancja | korelacja punktów zawodników tej samej drużyny | np. bramkarz i obrońcy jednego klubu (czyste konto) |
| Dywersyfikacja | limit 3 zawodników z klubu | dywersyfikacja wymuszona regułami |
| Koszty transakcyjne | kara −4 pkt za dodatkowy transfer | koszt stały, niezależny od wartości transakcji |
| Benchmark rynkowy | średni wynik wszystkich menedżerów | publiczny i aktualizowany co kolejkę |

Źródło: opracowanie własne na podstawie: H. Markowitz, *Portfolio Selection*, op. cit.

Najważniejsza różnica dotyczy podzielności aktywów. W modelu Markowitza udziały *wᵢ* są liczbami rzeczywistymi. W FPL zawodnika można mieć w składzie albo nie, co przekształca problem w zadanie programowania całkowitoliczbowego. To ważna przesłanka wyboru metody optymalizacyjnej w rozdziale 3.

### 1.4.3. Problem plecakowy i programowanie całkowitoliczbowe

Klasycznym modelem alokacji niepodzielnych zasobów jest problem plecakowy (*knapsack problem*), jedno z podstawowych zadań optymalizacji kombinatorycznej. W wersji binarnej dany jest zbiór przedmiotów o wartościach *vᵢ* i wagach *cᵢ* oraz plecak o pojemności *B*. Należy wybrać podzbiór przedmiotów o maksymalnej łącznej wartości, nie przekraczając pojemności²²:

```latex
\max \sum_{i=1}^{n} v_i \, x_i \quad \text{p.w.} \quad \sum_{i=1}^{n} c_i \, x_i \le B, \qquad x_i \in \{0, 1\}
```

Wybór składu w FPL jest wielowymiarowym uogólnieniem tego zadania. Wartością *vᵢ* jest oczekiwana liczba punktów zawodnika, wagą *cᵢ* – jego cena, a pojemnością – budżet. Do ograniczenia budżetowego dochodzą ograniczenia pozycyjne, klubowe i formacyjne, a w ujęciu wielookresowym także dotyczące transferów. Problem plecakowy należy do klasy problemów NP-trudnych²³. Dla instancji o rozmiarze typowym dla FPL współczesne solwery programowania całkowitoliczbowego mieszanego (MILP) znajdują jednak rozwiązania optymalne w ciągu sekund, co potwierdziły obliczenia opisane w rozdziale 3.

Ten sam aparat formalny opisuje szeroką klasę rzeczywistych problemów zarządczych: dobór projektów inwestycyjnych przy ograniczonym budżecie, alokację pracowników do zadań, planowanie obsady zmian czy wybór portfela produktów. W każdym z tych przypadków decydent łączy dwa zadania: **predykcji** (oszacowania wartości *vᵢ* każdej opcji) i **optymalizacji** (wyboru najlepszej kombinacji przy znanych wartościach). Rozdzielenie tych zadań ma kluczowe znaczenie dla niniejszej pracy.

### 1.4.4. Predykcja a jakość decyzji

Z rozdzielenia predykcji i optymalizacji wynika obserwacja o fundamentalnym znaczeniu: trafność predykcji nie przekłada się liniowo na jakość decyzji. Można wskazać co najmniej trzy mechanizmy tego zjawiska.

1. **Asymetria znaczenia błędów.** Standardowe miary trafności (RMSE, MAE) traktują jednakowo błąd prognozy dla rezerwowego za 4,0 mln, który nigdy nie wejdzie do składu, i dla kandydata na kapitana. Dla jakości decyzji znaczenie mają jednak niemal wyłącznie błędy w górnym ogonie rozkładu, gdzie rozstrzyga się wybór.
2. **Znaczenie uporządkowania, a nie wartości.** Optymalizator potrzebuje poprawnego *rankingu* opcji przy danej cenie, a nie dokładnych wartości. Model obciążony systematycznie, ale zachowujący poprawne uporządkowanie, może prowadzić do lepszych decyzji niż model nieobciążony o dużej wariancji.
3. **Klątwa optymalizatora.** J.E. Smith i R.L. Winkler wykazali, że wybór opcji o najwyższej szacowanej wartości systematycznie prowadzi do rozczarowania. Optymalizator preferuje bowiem opcje, których wartość została przeszacowana przez błąd losowy. Im więcej opcji i im większy szum prognoz, tym silniejszy efekt²⁴.

Nurt literatury określany jako *predict-then-optimize* formalizuje ten problem. A.N. Elmachtoub i P. Grigas proponują uczenie modeli predykcyjnych z funkcją straty, która mierzy jakość wynikającej z nich decyzji, a nie błąd prognozy²⁵. Kwestia ta jest podstawą hipotezy dotyczącej relacji między trafnością statystyczną a jakością decyzji (zob. podrozdział 1.7).

> **Przypisy do podrozdziału 1.4**
>
> ¹⁸ F.H. Knight, *Risk, Uncertainty and Profit*, op. cit., s. \[strona\].
>
> ¹⁹ Tamże, s. \[strona\].
>
> ²⁰ H. Markowitz, *Portfolio Selection*, „The Journal of Finance” 1952, vol. 7, nr 1, s. 77–91.
>
> ²¹ Tamże.
>
> ²² H. Kellerer, U. Pferschy, D. Pisinger, *Knapsack Problems*, Springer, Berlin 2004, s. \[strona\].
>
> ²³ Tamże, s. \[strona\].
>
> ²⁴ J.E. Smith, R.L. Winkler, *The Optimizer’s Curse: Skepticism and Postdecision Surprise in Decision Analysis*, „Management Science” 2006, vol. 52, nr 3, s. 311–322.
>
> ²⁵ A.N. Elmachtoub, P. Grigas, *Smart “Predict, then Optimize”*, „Management Science” 2022, vol. 68, nr 1, s. 9–26.

## 1.5. Zarządzanie oparte na danych i systemy wspomagania decyzji

### 1.5.1. Systemy wspomagania decyzji

Pojęcie systemu wspomagania decyzji (*Decision Support System*, DSS) ukształtowało się na początku lat 70. XX wieku. G.A. Gorry i M.S. Scott Morton zaproponowali ramę, która łączyła rozróżnienie Simona na decyzje ustrukturyzowane i nieustrukturyzowane z trzema poziomami działalności zarządczej: kontrolą operacyjną, kontrolą zarządczą i planowaniem strategicznym²⁶. Autorzy wskazali, że klasyczne systemy informacyjne dobrze obsługują decyzje ustrukturyzowane. Decyzje częściowo ustrukturyzowane wymagają natomiast systemów, które wspierają osąd decydenta, a nie go zastępują²⁷. Tabela 1.5 przedstawia tę ramę z przykładami decyzji w FPL.

**Tabela 1.5.** Rama Gorry’ego i Scotta Mortona zastosowana do decyzji w FPL

| Stopień ustrukturyzowania | Kontrola operacyjna | Kontrola zarządcza | Planowanie strategiczne |
| --- | --- | --- | --- |
| Ustrukturyzowane | ustawienie wyjściowej XI przy znanych prognozach | wybór transferu w ramach darmowych transferów | struktura budżetu na początek sezonu |
| Częściowo ustrukturyzowane | wybór kapitana przy niepewnych minutach | decyzja o płatnym transferze | harmonogram użycia chipów |
| Nieustrukturyzowane | reakcja na nagłą kontuzję przed zamknięciem kolejki | ocena wpływu zmiany trenera | strategia względem rywali w lidze |

Źródło: opracowanie własne na podstawie: G.A. Gorry, M.S. Scott Morton, *A Framework for Management Information Systems*, op. cit.

Model opracowany w niniejszej pracy ma typową budowę systemu wspomagania decyzji. Składa się z warstwy danych (oficjalny interfejs danych FPL i archiwalne zbiory danych), warstwy modeli (model predykcyjny i model optymalizacyjny) oraz warstwy przekazywania wyników menedżerowi w postaci rekomendacji.

### 1.5.2. Organizacja konkurująca analityką

Spadek kosztów gromadzenia i przetwarzania danych przekształcił DSS z niszowego narzędzia w element strategii organizacji. T.H. Davenport i J.G. Harris wprowadzili pojęcie organizacji konkurującej analityką (*competing on analytics*). W takiej organizacji analiza ilościowa jest źródłem trwałej przewagi konkurencyjnej, a decyzje na wszystkich szczeblach opierają się na danych, a nie na intuicji. Jako jeden z przykładów autorzy wskazali profesjonalne kluby sportowe²⁸.

W tej perspektywie wyróżnia się różne poziomy zaawansowania analityki: od opisu tego, co się stało, przez prognozę tego, co się stanie, po wskazanie, co należy zrobić²⁹. Model z niniejszej pracy obejmuje dwa wyższe poziomy. Warstwa uczenia maszynowego realizuje analitykę predykcyjną, a warstwa optymalizacyjna – preskryptywną.

Empiryczne potwierdzenie wartości zarządzania opartego na danych (*data-driven decision making*, DDD) przyniosły badania E. Brynjolfssona, L.M. Hitta i H.H. Kim. Na próbie 179 dużych amerykańskich przedsiębiorstw wykazali oni, że firmy stosujące DDD miały produktywność wyższą o 5–6%, niż wynikałoby to z ich inwestycji w technologie informacyjne i innych czynników³⁰.

### 1.5.3. Predykcja statystyczna a ocena ekspercka

Pytanie, czy formalne reguły przewidują lepiej niż ludzcy eksperci, ma w literaturze długą historię. Zapoczątkowały je prace P.E. Meehla z lat 50. XX wieku, który porównywał predykcje kliniczne psychologów z predykcjami opartymi na prostych formułach. Metaanaliza W.M. Grove’a i współpracowników objęła 136 badań. Predykcja mechaniczna była w niej przeciętnie o około 10% trafniejsza od klinicznej, a przypadki przewagi ekspertów były nieliczne³¹. D. Kahneman interpretuje te wyniki jako konsekwencję niespójności ludzkiego osądu: ekspert ocenia ten sam przypadek różnie w zależności od kontekstu, a formuła jest stabilna³².

Przewaga algorytmu nie jest jednak uniwersalna. D. Kahneman i G. Klein, reprezentujący przeciwstawne tradycje badawcze, uzgodnili, kiedy intuicja ekspercka może być trafna. Muszą być spełnione dwa warunki: środowisko jest na tyle regularne, by można je przewidywać, a ekspert miał okazję nauczyć się tych regularności dzięki długiej praktyce z szybką i jednoznaczną informacją zwrotną³³. FPL spełnia drugi warunek tylko częściowo. Informacja zwrotna jest szybka (co tydzień), ale silnie zaszumiona, co utrudnia odróżnienie dobrej decyzji od szczęśliwego wyniku. Dlatego ocena strategii w części empirycznej obejmuje wiele kolejek i testy istotności statystycznej.

### 1.5.4. Awersja do algorytmów

Nawet jeśli algorytm przewiduje lepiej, decydenci nie zawsze z niego korzystają. B.J. Dietvorst, J.P. Simmons i C. Massey opisali zjawisko awersji do algorytmów (*algorithm aversion*). Uczestnicy ich eksperymentów, którzy widzieli, że algorytm popełnia błędy, rzadziej z niego korzystali. Działo się tak nawet wtedy, gdy algorytm był trafniejszy od nich samych³⁴. Ludzie łatwiej wybaczają błędy ludzkie niż algorytmiczne.

Zjawisko to ma znaczenie dla interpretacji wyników niniejszej pracy. W FPL dostępne są liczne narzędzia predykcyjne, w tym prognozy punktów publikowane przez organizatora gry. Mimo to przeciętny menedżer podejmuje decyzje w dużej mierze intuicyjnie. Ewentualna przewaga modelu nad średnią rynkową nie będzie więc wynikać z dostępu do unikatowej informacji, lecz z konsekwentnego stosowania reguły. To ten sam mechanizm, który tłumaczy przewagę formuł nad ekspertami³⁵.

> **Przypisy do podrozdziału 1.5**
>
> ²⁶ G.A. Gorry, M.S. Scott Morton, *A Framework for Management Information Systems*, op. cit.
>
> ²⁷ Tamże.
>
> ²⁸ T.H. Davenport, J.G. Harris, *Competing on Analytics: The New Science of Winning*, Harvard Business School Press, Boston 2007, s. \[strona\].
>
> ²⁹ Tamże, s. \[strona\].
>
> ³⁰ E. Brynjolfsson, L.M. Hitt, H.H. Kim, *Strength in Numbers: How Does Data-Driven Decisionmaking Affect Firm Performance?*, working paper, SSRN 2011, https://ssrn.com/abstract=1819486 \[dostęp: data do uzupełnienia\].
>
> ³¹ W.M. Grove, D.H. Zald, B.S. Lebow, B.E. Snitz, C. Nelson, *Clinical versus Mechanical Prediction: A Meta-Analysis*, „Psychological Assessment” 2000, vol. 12, nr 1, s. 19–30.
>
> ³² D. Kahneman, *Pułapki myślenia…*, op. cit., s. \[strona\].
>
> ³³ D. Kahneman, G. Klein, *Conditions for Intuitive Expertise: A Failure to Disagree*, „American Psychologist” 2009, vol. 64, nr 6, s. 515–526.
>
> ³⁴ B.J. Dietvorst, J.P. Simmons, C. Massey, *Algorithm Aversion: People Erroneously Avoid Algorithms after Seeing Them Err*, „Journal of Experimental Psychology: General” 2015, vol. 144, nr 1, s. 114–126.
>
> ³⁵ D. Kahneman, *Pułapki myślenia…*, op. cit., s. \[strona\]; W.M. Grove i in., *Clinical versus Mechanical Prediction…*, op. cit.

## 1.6. Sport jako laboratorium badań nad decyzjami menedżerskimi

### 1.6.1. Analityka jako źródło przewagi w sporcie

Sport zawodowy od dawna służy do testowania teorii ekonomicznych i zarządczych, ponieważ udostępnia szczegółowe, publiczne dane o wydajności i decyzjach kadrowych (szerzej w podrozdziale 2.1). Najbardziej znanym przykładem zastosowania analityki do decyzji menedżerskich jest klub baseballowy Oakland Athletics. Klub o jednym z najniższych budżetów płacowych w lidze osiągał na początku XXI wieku wyniki porównywalne z najbogatszymi rywalami. Mechanizmem przewagi była identyfikacja umiejętności niedoszacowanych przez rynek, przede wszystkim zdolności do zdobywania baz (*on-base percentage*), i kompletowanie zespołu z zawodników, których cena była niższa niż ich wkład w zwycięstwa³⁶. Z punktu widzenia zarządzania była to strategia arbitrażu na nieefektywnym rynku pracy.

J.K. Hakes i R.D. Sauer zweryfikowali tę tezę ekonometrycznie. Wykazali, że rynek płac w baseballu rzeczywiście niedowartościowywał umiejętność zdobywania baz. Gdy jednak wiedza ta się upowszechniła, wynagrodzenia szybko się dostosowały, a przewaga zanikła³⁷. Wniosek ma ogólniejsze znaczenie: przewaga oparta na analityce jest trwała tylko wtedy, gdy analityka jest stale rozwijana. Jest to istotne dla FPL, gdzie coraz więcej menedżerów korzysta z publicznie dostępnych modeli i danych.

### 1.6.2. Metryki oczekiwane w piłce nożnej

Piłka nożna długo opierała się analityce ilościowej. Wynikało to z jej specyfiki: niewielkiej liczby bramek, ciągłości gry i silnych współzależności między zawodnikami. Pojedyncza bramka jest zdarzeniem rzadkim, więc liczba goli jest słabą miarą jakości gry w krótkim okresie.

Odpowiedzią na ten problem są gole oczekiwane (*expected goals*, xG). Wartość xG strzału to szacowane prawdopodobieństwo, że strzał o danych cechach (odległość, kąt, część ciała, typ akcji) zakończy się bramką. Analogicznie definiuje się asysty oczekiwane (*expected assists*, xA). Kluczową własnością metryk oczekiwanych jest oddzielenie jakości procesu (tworzenia dogodnych sytuacji) od losowej realizacji wyniku (bramki lub jej braku). Z perspektywy teorii decyzji xG jest więc narzędziem przeciwdziałania błędom opisanym w podrozdziale 1.3, zwłaszcza ignorowaniu regresji do średniej. Źródła danych o metrykach oczekiwanych wykorzystane w pracy omówiono w podrozdziale 2.5.

### 1.6.3. Gry fantasy jako środowisko quasi-eksperymentalne

Gry typu fantasy przenoszą decyzje menedżerskie z poziomu klubu na poziom indywidualnego uczestnika. Uczestnik kompletuje wirtualny zespół z rzeczywistych zawodników, a wynik zależy od ich rzeczywistych osiągnięć. Fantasy Premier League jest jedną z największych gier tego typu; jej skalę i zasady opisano w rozdziale 2.

Z perspektywy metodologii badań nad decyzjami FPL ma kilka unikatowych zalet:

- **identyczne warunki dla wszystkich decydentów** – każdy menedżer ma ten sam budżet, tę samą pulę zawodników i te same reguły;
- **obiektywna i natychmiastowa miara wyniku** – liczba punktów jest jednoznaczna, publiczna i aktualizowana co kolejkę;
- **dostępność benchmarku rynkowego** – średni wynik wszystkich menedżerów jest znany, co pozwala porównać strategię algorytmiczną z zagregowanymi decyzjami ludzkimi;
- **brak kosztów błędu w realnej gospodarce** – testy strategii nie generują strat finansowych ani organizacyjnych;
- **powtarzalność** – dane historyczne pozwalają odtworzyć warunki dowolnej kolejki i przetestować alternatywne strategie (*backtesting*).

Literatura akademicka poświęcona FPL jest nieliczna, ale traktuje grę jako problem decyzyjny. T. Matthews, S.D. Ramchurn i G. Chalkiadakis sformułowali zarządzanie zespołem FPL jako problem sekwencyjnego podejmowania decyzji przy niepełnej obserwowalności. Zastosowali metody uczenia ze wzmocnieniem i osiągnęli wyniki lepsze od większości ludzkich uczestników³⁸. D. Ramezani i T. Dinh sformułowali dobór składu FPL jako zadanie programowania całkowitoliczbowego mieszanego i porównali kilka metod prognozowania punktów na danych z sezonu 2023/24. Jako kierunek dalszych badań wskazali planowanie transferów w horyzoncie kroczącym oraz uwzględnienie chipów³⁹. Pierwszy z tych kierunków jest realizowany w niniejszej pracy.

Wyniki w FPL zależą zarówno od umiejętności, jak i od przypadku (zob. podrozdział 2.1). Ocena jakości decyzji na podstawie krótkiej serii wyników jest więc zawodna. Dlatego część empiryczna pracy opiera się na ewaluacji w wielu kolejkach i kilku sezonach oraz na testach istotności statystycznej, a nie na wyniku pojedynczej kolejki.

> **Przypisy do podrozdziału 1.6**
>
> ³⁶ J.K. Hakes, R.D. Sauer, *An Economic Evaluation of the Moneyball Hypothesis*, „Journal of Economic Perspectives” 2006, vol. 20, nr 3, s. 173–185.
>
> ³⁷ Tamże.
>
> ³⁸ T. Matthews, S.D. Ramchurn, G. Chalkiadakis, *Competing with Humans at Fantasy Football: Team Formation in Large Partially-Observable Domains*, „Proceedings of the AAAI Conference on Artificial Intelligence” 2012, vol. 26, nr 1, s. 1394–1400.
>
> ³⁹ D. Ramezani, T. Dinh, *A Data-Driven Framework for Team Selection in Fantasy Premier League*, arXiv:2505.02170v3, 2026, https://arxiv.org/abs/2505.02170 \[dostęp: 14.11.2026\].

## 1.7. Podsumowanie rozdziału i luka badawcza

### 1.7.1. Synteza rozważań teoretycznych

Przegląd literatury pozwala sformułować spójny wywód, który stanowi podstawę dalszej części pracy. Po pierwsze, decyzja menedżerska jest procesem wieloetapowym, a granica między decyzjami programowalnymi i nieprogramowalnymi przesuwa się wraz z rozwojem metod ilościowych (podrozdział 1.1). Po drugie, rzeczywisty decydent działa w warunkach racjonalności ograniczonej i zamiast optymalizować, poszukuje rozwiązań zadowalających (1.2). Po trzecie, stosowane przez niego heurystyki prowadzą do systematycznych błędów, choć w określonych środowiskach mogą być skuteczne (1.3).

Po czwarte, problemy alokacji ograniczonych zasobów między aktywa o niepewnych stopach zwrotu mają dobrze rozwiniętą reprezentację formalną, od teorii portfela po programowanie całkowitoliczbowe. Pozwala ona oddzielić zadanie predykcji od zadania optymalizacji (1.4). Po piąte, zarządzanie oparte na danych ma udokumentowany pozytywny wpływ na wyniki przedsiębiorstw, a predykcja statystyczna przeważnie przewyższa ocenę ekspercką. Decydenci nie zawsze jednak z niej korzystają (1.5). Po szóste, sport, a w szczególności gry fantasy, oferują warunki quasi-eksperymentalne, które umożliwiają empiryczne zweryfikowanie tych tez (1.6).

### 1.7.2. Luka badawcza

Analiza literatury pozwala wskazać trzy obszary, w których stan wiedzy jest niepełny.

1. **Oderwanie literatury zarządczej od technicznej.** Prace poświęcone FPL, omówione w podrozdziale 1.6.3, mają charakter informatyczny lub z zakresu badań operacyjnych. Koncentrują się na trafności modeli i efektywności algorytmów, a nie interpretują wyników w kategoriach teorii decyzji menedżerskich, racjonalności ograniczonej czy błędów poznawczych. Brakuje prac, które traktowałyby model algorytmiczny jako system wspomagania decyzji w rozumieniu nauk o zarządzaniu.
2. **Pominięcie relacji między trafnością predykcji a jakością decyzji.** Modele predykcyjne w sporcie ocenia się zwykle miarami błędu prognozy (RMSE, MAE). Jak pokazano w podrozdziale 1.4.4, nie muszą one być dobrymi wskaźnikami jakości decyzji podejmowanych na ich podstawie. Empiryczna weryfikacja tej relacji w środowisku o realistycznej strukturze ograniczeń pozostaje rzadkością.
3. **Brak porównania z rzeczywistymi, zagregowanymi decyzjami ludzkimi.** Eksperymenty dotyczące relacji człowiek–algorytm, przywołane w podrozdziale 1.5.4, prowadzi się zwykle w warunkach laboratoryjnych i przy prostych zadaniach. FPL umożliwia porównanie strategii algorytmicznej z decyzjami milionów rzeczywistych decydentów w złożonym, wielookresowym problemie alokacyjnym.

### 1.7.3. Od teorii do hipotez badawczych

Przedstawione rozważania pozwalają wyprowadzić hipotezy weryfikowane w części empirycznej pracy. Tabela 1.6 zestawia je z ich podstawą teoretyczną.

**Tabela 1.6.** Hipotezy badawcze i ich zakorzenienie teoretyczne

| Hipoteza | Treść | Podstawa teoretyczna | Podrozdział |
| --- | --- | --- | --- |
| H1 | Strategia oparta na modelu algorytmicznym (predykcja i optymalizacja) osiąga istotnie wyższy wynik punktowy niż średnia decyzji menedżerów FPL. | racjonalność ograniczona; predykcja statystyczna a ocena ekspercka | 1.2, 1.5.3 |
| H2 | Predyktory oparte na metrykach oczekiwanych (xG, xA) prowadzą do trafniejszych prognoz niż predyktory oparte na historycznych punktach. | heurystyka reprezentatywności; regresja do średniej | 1.3.3, 1.6.2 |
| H3 | Uwzględnienie oczekiwanych minut gry poprawia trafność prognoz bardziej niż uwzględnienie trudności terminarza (FDR). | ryzyko a niepewność | 1.4.1 |
| H4 | Trafność statystyczna modelu predykcyjnego i jakość wynikających z niego decyzji nie są powiązane liniowo. | rozdzielenie predykcji i optymalizacji; klątwa optymalizatora | 1.4.3, 1.4.4 |

Źródło: opracowanie własne.

Hipoteza H4 stanowi główny wkład pracy do nauk o zarządzaniu. Jej potwierdzenie oznaczałoby, że przy wdrażaniu systemów predykcyjnych w organizacjach nie wystarczy oceniać ich trafności statystycznej. Konieczna jest też ocena jakości decyzji, które wspierają. Kolejny rozdział charakteryzuje środowisko FPL jako model zarządzania kapitałem ludzkim w warunkach ograniczeń budżetowych, w którym hipotezy te zostaną zweryfikowane.

## Bibliografia (pozycje wykorzystane w rozdziale 1)

Układ alfabetyczny, zgodnie z zasadami dyplomowania WZ UW. W gotowej pracy pozycje z wszystkich rozdziałów tworzą jedną bibliografię na końcu.

Banerjee A.V., *A Simple Model of Herd Behavior*, „The Quarterly Journal of Economics” 1992, vol. 107, nr 3, s. 797–817.

Barber B.M., Odean T., *Trading Is Hazardous to Your Wealth: The Common Stock Investment Performance of Individual Investors*, „The Journal of Finance” 2000, vol. 55, nr 2, s. 773–806.

Brynjolfsson E., Hitt L.M., Kim H.H., *Strength in Numbers: How Does Data-Driven Decisionmaking Affect Firm Performance?*, working paper, SSRN 2011, https://ssrn.com/abstract=1819486.

Davenport T.H., Harris J.G., *Competing on Analytics: The New Science of Winning*, Harvard Business School Press, Boston 2007.

Dietvorst B.J., Simmons J.P., Massey C., *Algorithm Aversion: People Erroneously Avoid Algorithms after Seeing Them Err*, „Journal of Experimental Psychology: General” 2015, vol. 144, nr 1, s. 114–126.

Elmachtoub A.N., Grigas P., *Smart “Predict, then Optimize”*, „Management Science” 2022, vol. 68, nr 1, s. 9–26.

Gigerenzer G., Gaissmaier W., *Heuristic Decision Making*, „Annual Review of Psychology” 2011, vol. 62, s. 451–482.

Gorry G.A., Scott Morton M.S., *A Framework for Management Information Systems*, „Sloan Management Review” 1971, vol. 13, nr 1, s. 55–70.

Grove W.M., Zald D.H., Lebow B.S., Snitz B.E., Nelson C., *Clinical versus Mechanical Prediction: A Meta-Analysis*, „Psychological Assessment” 2000, vol. 12, nr 1, s. 19–30.

Hakes J.K., Sauer R.D., *An Economic Evaluation of the Moneyball Hypothesis*, „Journal of Economic Perspectives” 2006, vol. 20, nr 3, s. 173–185.

Kahneman D., *Pułapki myślenia. O myśleniu szybkim i wolnym*, Media Rodzina, Poznań 2012.

Kahneman D., Klein G., *Conditions for Intuitive Expertise: A Failure to Disagree*, „American Psychologist” 2009, vol. 64, nr 6, s. 515–526.

Kahneman D., Tversky A., *Prospect Theory: An Analysis of Decision under Risk*, „Econometrica” 1979, vol. 47, nr 2, s. 263–291.

Kellerer H., Pferschy U., Pisinger D., *Knapsack Problems*, Springer, Berlin 2004.

Knight F.H., *Risk, Uncertainty and Profit*, Houghton Mifflin, Boston 1921.

Markowitz H., *Portfolio Selection*, „The Journal of Finance” 1952, vol. 7, nr 1, s. 77–91.

Matthews T., Ramchurn S.D., Chalkiadakis G., *Competing with Humans at Fantasy Football: Team Formation in Large Partially-Observable Domains*, „Proceedings of the AAAI Conference on Artificial Intelligence” 2012, vol. 26, nr 1, s. 1394–1400.

Mintzberg H., Raisinghani D., Théorêt A., *The Structure of “Unstructured” Decision Processes*, „Administrative Science Quarterly” 1976, vol. 21, nr 2, s. 246–275.

Neumann J. von, Morgenstern O., *Theory of Games and Economic Behavior*, Princeton University Press, Princeton 1944.

Ramezani D., Dinh T., *A Data-Driven Framework for Team Selection in Fantasy Premier League*, arXiv:2505.02170v3, 2026, https://arxiv.org/abs/2505.02170.

Samuelson W., Zeckhauser R., *Status Quo Bias in Decision Making*, „Journal of Risk and Uncertainty” 1988, vol. 1, nr 1, s. 7–59.

Simon H.A., *A Behavioral Model of Rational Choice*, „The Quarterly Journal of Economics” 1955, vol. 69, nr 1, s. 99–118.

Simon H.A., *The New Science of Management Decision*, Harper & Row, New York 1960.

Smith J.E., Winkler R.L., *The Optimizer’s Curse: Skepticism and Postdecision Surprise in Decision Analysis*, „Management Science” 2006, vol. 52, nr 3, s. 311–322.

Tversky A., Kahneman D., *Judgment under Uncertainty: Heuristics and Biases*, „Science” 1974, vol. 185, nr 4157, s. 1124–1131.
