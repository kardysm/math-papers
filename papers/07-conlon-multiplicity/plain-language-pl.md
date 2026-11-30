# Praca 7 przystępnym językiem

*Przystępne omówienie pracy „Rekurencja progowa Conlona dla krotności Ramseya: jawna skala, dokładny
wykładnik jednostronny i postać zamknięta stałej Conlona” ([`main-pl.pdf`](main-pl.pdf); oryginał angielski
[`main.pdf`](main.pdf)). Praca jest wersją roboczą: nie była recenzowana, nie została wysłana do czasopisma
ani opublikowana w arXiv. Angielska wersja tego tekstu: [`plain-language.md`](plain-language.md).*

## Zliczanie jednokolorowych klik

Czerwono-niebieskie kolorowanie grafu pełnego na $n$ wierzchołkach zawsze zawiera wiele jednokolorowych
kopii małej kliki. Niech $k_t(n)$ będzie najmniejszą możliwą liczbą jednokolorowych $K_t$ w takim
kolorowaniu, a $c_t$ — granicznym ułamkiem $k_t(n)/\binom nt$.

Erdős zauważył, że ograniczenie Ramseya daje $c_t\ge4^{-(1+o(1))t^2}$. Conlon poprawił to do
$c_t\ge C^{-(1+o(1))t^2}$ ze $C\approx2{,}18$. Jego dowód dzieli zbiór wierzchołków raz za razem, używając na
każdym kroku **progu**: próg decyduje, jaką część bieżącego zbioru zatrzymać po każdej stronie. Próg zależy
od bieżącej pary $(k,l)$ wciąż poszukiwanych rozmiarów klik.

Conlon zdefiniował swoją stałą pośrednio, przez graniczne rozwiązanie równania różniczkowego. Zauważył, że
jego dokładna rekurencja dla najlepszych progów ,,appears to be very difficult to solve explicitly''.
Praca bada tę rekurencję bezpośrednio.

## Pierwszy wynik: rekurencja działa dla każdego $n$

**Twierdzenie.** Dla każdej tablicy progowej, każdych $k,l\ge1$ i każdego $n$ każde czerwono-niebieskie
kolorowanie $K_n$ ma co najmniej $U_{k,l}(n-c_{k,l})_+^k$ uporządkowanych czerwonych $K_k$ albo co najmniej
$V_{k,l}(n-c_{k,l})_+^l$ uporządkowanych niebieskich $K_l$. Wielkości $U,V,c$ są obliczane z progów przez
jawną rekurencję.

To twierdzenie Conlona ze składnikiem błędu zastąpionym jawnym **przesunięciem** $c_{k,l}$. Zliczanie klik
uporządkowanych, a nie nieuporządkowanych, czyni indukcję dokładną.

Dlaczego: na każdym kroku albo wiele wierzchołków ma duży stopień niebieski, albo wiele ma duży stopień
czerwony. W pierwszym przypadku stosujemy indukcję wewnątrz niebieskich sąsiedztw; jeśli jedno z nich ma
dość czerwonych klik, koniec, a w przeciwnym razie niebieskie kliki składają się w dość niebieskich $K_l$.
Drugi przypadek jest taki sam z zamienionymi kolorami. Przesunięcie płaci za wierzchołki tracone na każdym
kroku.

Przy dowolnych progach ograniczenie nie mówi nic poniżej około $4^t/(4\sqrt{\pi t})$ wierzchołków, bo tam
przesunięcie jest większe niż $n$. Przy progach najlepszych dla krotności ograniczenie zaczyna działać
dopiero od około $C^{2t}\approx4{,}75^t$ wierzchołków.

## Drugi wynik: dokładny wykładnik jednostronny

Czasem chcemy zliczać tylko czerwone $K_k$ w kolorowaniu, które nie ma niebieskiej $K_l$. Rekurencja samego
$U$ obsługuje ten **jednostronny** problem.

**Twierdzenie.** Dla każdej tablicy progowej i wszystkich $K,L\ge2$
$$-\log_2U_{K,L}\ \ge\ K^2g(L/K)-O\bigl((K+L)\log(K+L)\bigr),$$
a pewna jawna tablica osiąga to z tym samym błędem. Zatem optymalny wykładnik wynosi dokładnie
$K^2g(L/K)$, z dokładnością do składników niższego rzędu.

Funkcja $g$ jest dana jawną całką. Spełnia $2^{-g'(t)}+2^{-(2g(t)-t g'(t))}=1$, jest rosnąca i wklęsła
oraz $g(1)=1{,}1247168648\ldots$. Praca podaje zarówno dolne ograniczenie obowiązujące dla każdej tablicy,
jak i górne dla jednej jawnej tablicy; oba zgadzają się z dokładnością do $O((K+L)\log(K+L))$.

Dlaczego: rekurencja to problem najkrótszej ścieżki na kracie. Błądzenie losowe z odpowiednimi
prawdopodobieństwami zamienia rekurencję w średnią, a lemat o dualności mówi, że maksimum jest co najmniej
równe średniej. Dla górnego ograniczenia starannie dobrana funkcja potencjału maleje na każdej ścieżce
o co najmniej koszt kroku.

## Trzeci wynik: stała Conlona w postaci zamkniętej

**Twierdzenie.** Równanie różniczkowe Conlona staje się liniowe po zamianie ról obu zmiennych. Wszystkie
jego rozwiązania są więc jawne. W szczególności
$$C=\frac{2^{u^*}}{\sqrt{2^{u^*}-1}}=2^{g(1)}=2.1805874735\ldots,$$
gdzie $u^*$ jest jedynym pierwiastkiem $u^*\int_{u^*}^\infty \frac{dv}{v^2(2^v-1)}=1$.

Pokazuje to, że stała Conlona jest dokładnie optymalnym jednostronnym wykładnikiem diagonalnym i że żaden
wybór progów nie może jej poprawić w ramach metody progowej. Praca sprawdza też postać zamkniętą
numerycznie: dokładne wartości zgadzają się z numerycznym rozwiązaniem równania różniczkowego we wszystkich
drukowanych cyfrach.

## Czego praca nie twierdzi

- Nie poprawia stałej Conlona. Dowodzi, że stała Conlona jest optymalna **w ramach metody progowej**;
  lepsze ograniczenie wymagałoby innego argumentu.
- Nie rozwiązuje wspólnej optymalizacji wykładnika i przesunięcia. Jawna tablica jest optymalna dla
  wykładnika, ale jej przesunięcie nie jest w ogólności optymalne; praca stawia to jako pytanie otwarte.
- Tabele numeryczne i porównania z równaniem różniczkowym są sprawdzeniami, a nie dowodami. Dowody są
  analityczne; skrypty znajdują się w `checks/`.
- Nie podaje nowych ograniczeń liczb Ramseya poza tym, co daje metoda progowa.
- Praca jest wersją roboczą i nie była recenzowana.

## Słowniczek

- **Krotność Ramseya:** najmniejsza liczba jednokolorowych kopii $K_t$ w kolorowaniu $K_n$.
- **Próg:** ułamek używany do podziału zbioru wierzchołków na jednym kroku rekurencji.
- **Klika uporządkowana:** klika zliczana wraz z porządkiem wierzchołków; dzięki temu rekurencja jest
  dokładna, bez czynników dwumianowych.
- **Jednostronny:** zliczanie czerwonych klik przy założeniu, że nie ma dużej niebieskiej kliki.
- **Wykładnik:** stała $g(1)$ w $c_t\ge2^{-(g(1)+o(1))t^2}$; podstawa wynosi $2^{g(1)}$.
- **Równanie różniczkowe zwyczajne:** równanie, przez granicę rozwiązań którego zdefiniowana jest stała
  Conlona.
- **Entropia binarna:** $h(p)=-p\log_2p-(1-p)\log_2(1-p)$.
