# Praca 1 przystępnym językiem

*Przystępne omówienie pracy „Lemat Fekete na wąskich, niecentralnych i uśrednionych oknach a iloraz kolejnych
diagonalnych liczb Ramseya” ([`main-pl.pdf`](main-pl.pdf); oryginał angielski [`main.pdf`](main.pdf)). Praca jest
wersją roboczą: nie była recenzowana, nie została wysłana do czasopisma ani opublikowana w arXiv. Angielska wersja
tego tekstu: [`plain-language.md`](plain-language.md).*

Praca ma dwie części: rodzinę wyników o tym, kiedy średnie się stabilizują (lematy typu Fekete), oraz jawne
ograniczenie tego, jak szybko diagonalne liczby Ramseya mogą rosnąć od jednego rozmiaru do następnego. Druga część
pozwala zastosować pierwszą do słynnego otwartego problemu Erdősa.

## Część 1: kiedy średnia się stabilizuje?

Niech $a(n)$ będzie kosztem zadania wielkości $n$, a dzielenie zadania nigdy nie szkodzi: $a(n+m)\le a(n)+a(m)$.
**Lemat Fekete** mówi, że wtedy koszt na jednostkę, $a(n)/n$, dąży do granicy. De Bruijn i Erdős (1952)
pokazali, że dopuszczalny jest mały człon błędu i że wystarczy wymagać nierówności dla **podziałów
zrównoważonych**, w których części różnią się co najwyżej dwukrotnie. Füredi i Ruzsa (2020) pokazali, że wystarczy
dowolny ustalony czynnik $\mu>1$, i zapytali, czy zadziałają nawet węższe okna: podziały, w których $m$ jest co
najwyżej równe $n+r(n)$, gdzie $r(n)$ rośnie wolniej niż $n$. Przypuszczali, że odpowiedź jest przecząca.

Praca odpowiada na ich pytanie dla ciągów, które nie skaczą (każdy krok $a(n+1)-a(n)$ jest ograniczony):

- **Twierdzenia 1.1 i 1.2 (wąskie okna).** Odpowiedź rozstrzyga dokładnie to, czy szereg $\sum_N (r(N)/N)^2/N$
  jest rozbieżny. Jeśli jest rozbieżny, granica istnieje; dopuszcza to na przykład $r(N)=N/\sqrt{\log N}$. Jeśli
  jest zbieżny, istnieje kontrprzykład: ciąg rosnący, który na oknie spełnia nierówność dokładnie, a mimo to jego
  koszt na jednostkę oscyluje bez końca.
- **Twierdzenie 1.3 (stałe okna).** Wystarcza dowolny ustalony zakres stosunków podziału, nawet taki, który w ogóle
  wyklucza podziały zrównoważone (na przykład tylko podziały, w których jedna część jest 2 do 3 razy większa od
  drugiej). Nie trzeba zakładać monotoniczności ani ograniczenia przyrostów; pozostaje tylko warunek małego błędu.
- **Twierdzenie 1.4 (okna uśrednione).** Wystarczy, by nierówność zachodziła *średnio* po zakresie podziałów, i to
  tylko przy rozmiarach, przy których $a(n)/n$ jest bliskie swojego najwyższego długoterminowego poziomu.

**Skąd ostry próg.** W skali logarytmicznej ciąg spełniający nierówność tylko dla idealnie zrównoważonych podziałów
może nieść powtarzającą się falę, która nigdy nie wygasa. Każdy lekko niezrównoważony podział popycha tę falę jak
jeden krok błądzenia losowego, z rozrzutem proporcjonalnym do nierównowagi. To, czy fala zostanie w końcu
wygładzona, zależy od łącznego rozrzutu, czyli od powyższego szeregu.

## Część 2: kolejne liczby Ramseya

**Liczba Ramseya $R(k,k)$** to najmniejsza liczba gości, która gwarantuje $k$ osób znających się nawzajem albo $k$
osób wzajemnie sobie obcych. Te liczby rosną wykładniczo, gdzieś między około $1{,}41^k$ a $3{,}8^k$. To, czy
$R(k,k)^{1/k}$ ma granicę, to **problem Erdősa nr 77**, który pozostaje otwarty.

Logarytm, $L(k)=\log_2R(k,k)$, zamienia pytania o tę granicę w pytania o $L(k)/k$, czyli dokładnie w sytuację z
części 1. Twierdzenia o oknach wymagają jednak, by $L$ miało ograniczone kroki, czyli by iloraz
$R(k+1,k+1)/R(k,k)$ był ograniczony.

**Twierdzenie 1.5.** $R(k+1,k+1)\le 50\,R(k,k)$ dla każdego $k$, a dla dużych $k$ iloraz wynosi co najwyżej około
48,29.

Ograniczoność ilorazu wynikała już ze starego twierdzenia Erdősa i Szemerédiego, ale bez jawnej stałej; jawna
wersja tego twierdzenia z 2026 roku daje około 4718. Klasyczne ograniczenie, $2(k-1)R(k,k)+2$, rośnie wraz z $k$.
Argument pracy jest krótki i samodzielny: w kolorowaniu bez dużej jednokolorowej grupy zlicza osoby wokół
największej czerwonej grupy, z parametrem dobranym w okolicy $0{,}041k$. „Co najwyżej 50 dla każdego $k$” łączy
dokładne sprawdzenie komputerowe dla $k\le1500$ (najgorszy iloraz to 47,63 przy $k=1478$) z oszacowaniem dla
$k\ge1000$.

**Wniosek 1.6.** Połączenie obu części daje kilka warunków, z których każdy jest słabszy od klasycznego, a każdy
pociągałby istnienie granicy w problemie Erdősa nr 77.

## Czego praca nie twierdzi

- Nie rozwiązuje problemu Erdősa nr 77. Wniosek jest redukcją: jego warunki to nadal stwierdzenia o liczbach
  Ramseya, które trzeba by udowodnić na podstawie kolorowań. Warunek uśredniony jest tylko nieznacznie słabszy od
  punktowego przy rozmiarach, które mają znaczenie.
- Sama ograniczoność ilorazu może być uważana za wiedzę folklorystyczną. Nowe są jawna stała 50 i twierdzenia o
  oknach; w literaturze nie znaleziono wcześniejszej jawnej stałej ani wersji lematu Fekete dla okien.
- Sprawdzenia komputerowe używają dokładnej arytmetyki wymiernej i przedziałowej. Formalny dowód w Lean obejmuje
  wcześniejszą, bardziej zgrubną stałą (8000) oraz lematy o stałych i uśrednionych oknach, ale nie stałą 50 ani
  twierdzeń o wąskich oknach.
- Praca nie była recenzowana.

## Słowniczek

- **Podaddytywność:** podział zadania nigdy nie kosztuje więcej niż wykonanie go w całości: $a(n+m)\le a(n)+a(m)$.
- **Okno:** zbiór podziałów $n+m$, dla których wymagamy nierówności.
- **Najwyższy długoterminowy poziom (granica górna):** największa wartość, w pobliże której $a(n)/n$ wciąż powraca.
- **Jawna stała:** liczba faktycznie wypisana, a nie taka, o której wiadomo tylko, że istnieje.
