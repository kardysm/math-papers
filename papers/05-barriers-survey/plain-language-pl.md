# Praca 5 przystępnym językiem

*Przystępne omówienie pracy „Trzy bariery dla dowodu, że $\lim R(k,k)^{1/k}$ istnieje”
([`main-pl.pdf`](main-pl.pdf); oryginał angielski [`main.pdf`](main.pdf)). Praca jest wersją roboczą: nie
była recenzowana, nie została wysłana do czasopisma ani opublikowana w arXiv. Angielska wersja tego tekstu:
[`plain-language.md`](plain-language.md).*

## Diagonalna granica Ramseya

Niech $R(k,k)$ będzie najmniejszym $n$, dla którego każde czerwono-niebieskie kolorowanie par zbioru $n$
wierzchołków zawiera jednokolorową klikę rozmiaru $k$. Liczby te rosną wykładniczo, ale nikt nie wie, czy
**podstawa** tego wzrostu ma granicę: czy $R(k,k)^{1/k}$ zbiega przy $k\to\infty$?

To problem Erdősa \#77. Najlepsze znane ograniczenia dają dolną granicę co najmniej $\sqrt2$, a górną co
najwyżej $3{,}8$. Pozytywna odpowiedź wynikałaby z **nierówności typu Fekete**: gdyby $\log_2R(k,k)$ było
w przybliżeniu subaddytywne lub superaddytywne na oknie podziałów, granica by istniała.

## Co dowodzi praca

Praca nie dowodzi, że granica istnieje, ani że nie istnieje. Dowodzi trzech **barier**: trzy naturalne
sposoby próby dowodu potrzebnej nierówności nie mogą działać.

### Bariera 1: znane nierówności nie wystarczają

Praca konstruuje jawną funkcję całkowitoliczbową $r(s,t)$, która spełnia długą listę własności znanych dla
prawdziwych liczb Ramseya: symetrię, rekurencję Erdősa–Szekeresa z poprawką parzystości
Greenwooda–Gleasona, nierówność Walkera, najlepsze znane asymptotyczne ograniczenia diagonalne
i pozadiagonalne, ograniczony stosunek $r(k+1,k+1)\le50r(k,k)$ oraz hipotezę diagonalną Lianga,
Radziszowskiego i Xu wraz z jej antyprzekątną iteracją.

Jednak $r(k,k)^{1/k}$ oscyluje między $2^{1{,}2}$ i $2^{1{,}5}$; nie ma granicy. Zatem każdy argument, który
korzysta tylko z tych nierówności i niczego więcej o prawdziwych liczbach Ramseya, stosowałby się także do
$r$ i ,,dowodziłby'' fałszywego wniosku.

Dlaczego: to argument **relatywizacji**, ta sama idea co w logice i teorii obliczalności. Dowód, który
przekształca tylko wymienione nierówności, nie odróżnia prawdziwej funkcji Ramseya od modelu, który spełnia
te same nierówności, ale zachowuje się inaczej.

### Bariera 2: produkty skręcone zawsze tworzą zakazaną klikę

Jednym z naturalnych sposobów dowodu superaddytywności jest złożenie kolorowań krytycznych dla $K_n$ i $K_m$
w kolorowanie $K_{n+m}$ za pomocą **produktu skręconego**: pary krzyżowe koloruje się mieszanką obu
kolorowań bazowych i skręcenia. Praca pokazuje, że każdy taki produkt skręcony zawiera jednokolorową klikę
rozmiaru co najmniej $n+m$, gdy mniejsza strona jest duża. Zatem nie może dawać świadectwa
superaddytywności.

Dlaczego: kolorowanie krytyczne dla $K_m$ zawsze zawiera jednokolorową $K_{m-1}$ w każdym kolorze.
Skręcenie może opóźnić zakazaną klikę, ale twierdzenie Ramseya zastosowane do skręcenia wymusza duży zbiór,
na którym skręcenie jest stałe, a wtedy obie kliki bazowe składają się w klikę rozmiaru $p(m-1)\ge n+m$.

Tę samą dychotomię sprawdzono przez analizę przypadków w asystencie dowodowym Lean, dla wszystkich
reguł lokalnych, które kolorują pary krzyżowe funkcją boolowską obu kolorów bazowych i skręcenia. Nie
obejmuje **podwójnie skręconych** produktów, które używają drugiego kolorowania bazowego; ten przypadek
pozostaje otwarty.

### Bariera 3: samo zliczanie kosztuje stałą Conlona

Trzecia droga to **usuwanie oparte na zliczaniu**: znalezienie dużego indukowanego podkolorowania bez $K_b$
wyłącznie na podstawie liczby jednokolorowych $K_b$ w całym kolorowaniu. Gdyby taki certyfikat oparty tylko
na zliczaniu mógł dowieść potrzebnej nierówności dziedziczenia, praca pokazuje, że implikowałby
$\limsup R(k,k)^{1/k}\le2{,}18058\ldots$, stałą krotności Conlona. Przy samym elementarnym progu
$\tau=1/2$ wniosek brzmi $\limsup\le2\sqrt2$.

Byłoby to spektakularne nowe ograniczenie górne, znacznie poniżej obecnego $3{,}8$. Nie chodzi o to, że
ograniczenie jest prawdziwe; chodzi o to, że dowód oparty tylko na zliczaniu musiałby je udowodnić, co jest
nieprawdopodobne. Zatem ta droga raczej nie da pożądanej nierówności bez nowego pomysłu.

Dlaczego: w skali wykładniczej krotność Ramseya wymusza wiele jednokolorowych $K_b$, gdy graf jest większy
niż $C^{2b}$. Certyfikat, który widzi tylko ich liczbę, może zatrzymać co najwyżej około $C^b$ wierzchołków,
podczas gdy ostre dziedziczenie wymaga czynnika $R(2b)/R(b)$, rzędu $2^{\Lambda b}$, gdzie $2^\Lambda$ to nieznana podstawa
liczb Ramseya. Oba wymagania dają się pogodzić tylko wtedy, gdy ta podstawa wynosi co najwyżej $C$, i stąd
wniosek $\limsup R(k,k)^{1/k}\le C$.

## Dalsze uwagi

- **Luka przy połowieniu jest ograniczeniem dolnym.** Gdyby
  $\log_2R(k,k+1)-\log_2R(\lceil k/2\rceil,k+1)\ge\gamma k$ dla wszystkich dużych $k$, to
  $\liminf R(k,k)^{1/k}\ge4^\gamma$. Zatem każde $\gamma>1/4$ pobiłoby dolne ograniczenie Erdősa z 1947
  roku. Argument zależnego losowego wyboru na dolnym ograniczeniu stopnia grafów krytycznych potrzebuje
  takiej luki; praca pokazuje, że ta konkretna droga nie może pobić stałej $4$, którą nierówność Walkera
  dałaby z hipotezy diagonalnej.
- **Usuwanie po wierzchołkach.** Ograniczenie typu Caro–Tuza mogłoby dowieść dziedziczenia z liczby klik
  przez wierzchołek. Praca szkicuje warunkową konsekwencję, ale wyraźnie mówi, że krok kasowania nie został
  niezależnie zweryfikowany, więc go nie twierdzi.

## Czego praca nie twierdzi

- Nie dowodzi, że $\lim R(k,k)^{1/k}$ nie istnieje. Dowodzi, że trzy konkretne rodzaje dowodu nie mogą
  ustalić, że istnieje.
- Model $r$ nie jest kontrprzykładem dla prawdziwych liczb Ramseya. Jest kontrprzykładem dla argumentów
  korzystających wyłącznie z wymienionych nierówności. Przy małych parametrach jest znacznie poniżej
  prawdziwych wartości.
- Bariera zliczania jest warunkowa: gdyby certyfikat oparty tylko na zliczaniu dowodził ostrego
  dziedziczenia, wynikłoby z tego ograniczenie górne. Praca nie twierdzi, że taki certyfikat istnieje.
- Twierdzenie o produktach skręconych obejmuje szeroką rodzinę reguł lokalnych, ale nie podwójnie skręcone
  produkty; to pytanie jest otwarte.
- Niektóre własności modelu korzystają z preprintu Bradača, który nie był recenzowany. Dokładne
  sprawdzenia obejmują parametry do $124$; stwierdzenia asymptotyczne są dowiedzione analitycznie.
- Część weryfikacji modelu jest wspomagana komputerowo (skrypty w `checks/`), a analiza przypadków w Lean
  jest sprawdzeniem formalnym, a nie dowodem ręcznym.
- Praca jest wersją roboczą i nie była recenzowana.

## Słowniczek

- **Liczba Ramseya $R(s,t)$:** najmniejsze $n$, dla którego każde czerwono-niebieskie kolorowanie $K_n$ ma
  czerwoną $K_s$ albo niebieską $K_t$.
- **Granica diagonalna:** granica $R(k,k)^{1/k}$, która kontroluje podstawę wykładniczą.
- **Subaddytywne / superaddytywne:** $L(a+b)\le L(a)+L(b)$ lub $L(a+b)\ge L(a)+L(b)$, z małym błędem.
- **Kolorowanie krytyczne:** kolorowanie $K_{R(k)-1}$ bez jednokolorowej $K_k$; dołączenie dowolnego
  wierzchołka ją tworzy.
- **Relatywizacja:** dowód, który stosowałby się również do modelu o tych samych własnościach, ale innym
  wniosku.
- **Produkt skręcony:** konstrukcja łącząca dwa kolorowania i skręcenie par krzyżowych.
- **Dziedziczenie:** stwierdzenie, że duże kolorowanie bez $K_{a+b}$ zawiera duże indukowane podkolorowanie
  bez $K_b$.
- **Krotność:** liczba jednokolorowych kopii kliki.
- **Stała Conlona:** stała $C\approx2{,}18$ w dolnym ograniczeniu Conlona na krotność Ramseya.
- **Lean:** asystent dowodowy, który sprawdza formalny dowód krok po kroku.
