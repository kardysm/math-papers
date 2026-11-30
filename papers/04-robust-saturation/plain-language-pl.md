# Praca 4 przystępnym językiem

*Przystępne omówienie pracy „Odporne nasycenie Ramseya” ([`main-pl.pdf`](main-pl.pdf); oryginał angielski
[`main.pdf`](main.pdf)). Praca jest wersją roboczą: nie była recenzowana, nie została wysłana do czasopisma
ani opublikowana w arXiv. Angielska wersja tego tekstu: [`plain-language.md`](plain-language.md).*

## Kolorowanie grafu pełnego

Weźmy zbiór $n$ osób. Każdą parę kolorujemy na czerwono, jeśli dwie osoby się znają, a na niebiesko, jeśli
się nie znają. **Klika** rozmiaru $k$ to zbiór $k$ osób, których wszystkie pary mają ten sam kolor.
Kolorowanie jest **bez $K_k$**, jeśli nie zawiera jednokolorowej kliki rozmiaru $k$.

**Liczba Ramseya $R(k)$** to najmniejsze $n$, dla którego każde czerwono-niebieskie kolorowanie $K_n$
zawiera jednokolorową $K_k$. Liczby Ramseya rosną bardzo szybko i ich obliczanie jest wyjątkowo trudne.

## Nasycenie

Kolorowanie bez $K_k$ jest **nasycone**, jeśli dołączenie jednego nowego wierzchołka, z dowolnymi kolorami
jego $n$ par, zawsze tworzy jednokolorową $K_k$. Innymi słowy, kolorowanie jest maksymalne ze względu na
uniknięcie $K_k$: nie można go rozszerzyć bez utworzenia zakazanej kliki.

Damásdi, Keszegh, Malec, Tompkins, Wang i Zamora udowodnili, że najmniejsze kolorowanie nasycone ma
dokładnie $(k-1)^2$ wierzchołków. Przykładem ekstremalnym jest **siatka**: ustaw wierzchołki w tablicy
$(k-1)\times(k-1)$, każdy wiersz zrób niebieską kliką, a każdą kolumnę czerwoną kliką. To znacznie mniej
niż liczba Ramseya, więc samo nasycenie nic nie mówi o tym, jak duża jest $R(k)$.

## Odporność: co, jeśli zmienimy kilka par?

Praca pyta, jak wiele z tego przetrwa zaburzenie. Kolorowanie jest **$t$-odporne**, jeśli każde kolorowanie
bez $K_k$, otrzymane z niego przez przekolorowanie co najwyżej $t$ par, jest nadal nasycone. Przez
$\mathrm{sat}_t(k)$ oznaczamy najmniejszą liczbę wierzchołków kolorowania $t$-odpornego bez $K_k$.

Dwa skrajne przypadki są natychmiastowe. Dla $t=0$ jest to zwykłe nasycenie, więc
$\mathrm{sat}_0(k)=(k-1)^2$. Dla $t$ równego co najmniej liczbie wszystkich par warunek mówi, że nie istnieje
kolorowanie bez $K_k$ na jednym dodatkowym wierzchołku, więc $\mathrm{sat}_t(k)=R(k)-1$. Praca bada zakres
pomiędzy.

## Pierwszy wynik: minimalne kolorowania nasycone to siatki

**Lemat.** Każde nasycone kolorowanie bez $K_k$ na dokładnie $(k-1)^2$ wierzchołkach jest siatką: jego
wierzchołki dzielą się na $k-1$ niebieskich klik (wiersze) i $k-1$ czerwonych klik (kolumny), a każdy
wiersz przecina każdą kolumnę dokładnie raz.

Dlaczego: weźmy największą niebieską klikę, usuńmy ją, weźmy największą niebieską klikę z reszty i tak
dalej. Jeśli mniej niż $k-1$ z tych klik ma rozmiar $k-1$, można dodać nowy wierzchołek czerwony względem
dużych klik i niebieski względem pozostałych; żaden kolor nie tworzy $K_k$. To przeczy nasyceniu. Zatem
niebieskie kliki tworzą już $k-1$ wierszy, a ten sam argument daje $k-1$ czerwonych kolumn.

Ten lemat czyni następny wynik skończonym: aby pokazać, że żadne minimalne kolorowanie nasycone nie jest
$1$-odporne, wystarczy sprawdzić siatki, a nie wszystkie kolorowania.

## Drugi wynik: pierwsze wartości

**Twierdzenie.** Dla $k=3,4,5,6$ żadna siatka na $(k-1)^2$ wierzchołkach nie jest $1$-odporna. Zatem
$\mathrm{sat}_1(k)\ge(k-1)^2+1$ dla tych $k$. Praca wyznacza też $\mathrm{sat}_1(3)=5$ oraz
$\mathrm{sat}_1(4)=12$.

Dla $k=5$ praca nie wyznacza dokładnej wartości. Przeszukuje kolorowania **cyrkulacyjne** (kolorowania
$\mathbb Z_n$, w których kolor pary zależy tylko od różnicy wierzchołków) i znajduje najmniejsze rzędy
$22,26,28,28,28,29$ dla $t=1,\dots,6$. Dają one ograniczenia górne, takie jak
$\mathrm{sat}_1(5)\le22$ i $\mathrm{sat}_2(5)\le26$, a nie dokładne wartości.

Dlaczego: sprawdzenia to dokładne obliczenia SAT. Program proponuje kolorowanie; drugi program szuka
małego zbioru przekolorowań i kolorów jednego nowego wierzchołka, które naruszyłyby odporność; każdy taki
kontrprzykład jest dodawany jako ograniczenie i pętla powtarza się aż do znalezienia kolorowania odpornego
albo dowodu niemożliwości. Przykład dla $k=4$ na $12$ wierzchołkach jest niezależnie sprawdzony metodą
wyczerpującą, a jego odporność wynosi dokładnie $1$, bo przekolorowanie dwóch konkretnych par niszczy
nasycenie.

## Trzeci wynik: odporności nie można składać z kawałków

**Wniosek.** Żadne kolorowanie bez $K_k$ nie zawiera dwóch rozłącznych indukowanych nasyconych
podkolorowań.

Dlaczego: gdyby nasycony kawałek leżał wewnątrz większego kolorowania bez $K_k$, dołączenie wierzchołka
spoza kawałka rozszerzyłoby kawałek bez utworzenia $K_k$, co przeczy nasyceniu. Zatem kusząca konstrukcja
— weź kilka rozłącznych nasyconych kopii i połącz je tak, aby przeciwnik musiał zużyć jedno przekolorowanie
na kopię — nie może działać.

## Główne pytanie otwarte

Praca pyta, jak $\mathrm{sat}_t(k)$ rośnie wraz z $t$, a w szczególności czy $t$-odporność dla $t$
wielomianowego w $k$ wymusza już rozmiar wykładniczy. Stawia hipotezę, że
$\mathrm{sat}_1(k)>(k-1)^2$ dla każdego $k\ge3$, i proponuje wersję ilościową: w nasyconej siatce liczba
par wierszowych i kolumnowych, których przekolorowanie tworzy zakazaną klikę, wynosi co najwyżej
$m\binom m2$, gdzie $m=k-1$. Hipoteza ilościowa pociąga pierwszą.

Uwaga heurystyczna wyjaśnia, dlaczego proste rozumowanie z losowym podziałem nie daje wykładniczego
ograniczenia dolnego: daje ono tylko rząd $\Omega(k)$ przy $t=k^{O(1)}$.

## Czego praca nie twierdzi

- Nie dowodzi, że żadne minimalne kolorowanie nasycone nie jest $1$-odporne dla każdego $k$. Twierdzenie
  obejmuje $k=3,4,5,6$ przez obliczenia, a ogólne stwierdzenie jest hipotezą.
- Nie wyznacza dokładnie $\mathrm{sat}_1(5)$ ani $\mathrm{sat}_2(5)$. Wartości $22$ i $26$ to ograniczenia
  górne z kolorowań cyrkulacyjnych.
- Nie podaje wykładniczego ograniczenia dolnego dla $\mathrm{sat}_t(k)$; to jest główne pytanie otwarte.
- Obliczenia są wspomagane komputerowo. To dokładne sprawdzenia SAT, a nie dowód ręczny; skrypty i wyniki
  znajdują się w `checks/`.
- Praca jest wersją roboczą i nie była recenzowana.

## Słowniczek

- **Graf pełny $K_n$:** $n$ wierzchołków z połączoną każdą parą.
- **Klika $K_k$:** $k$ wierzchołków z połączoną każdą parą.
- **Bez $K_k$:** nie zawiera jednokolorowej $K_k$.
- **Nasycone:** maksymalne bez $K_k$; dołączenie dowolnego wierzchołka tworzy $K_k$.
- **Kolorowanie krytyczne:** kolorowanie bez $K_k$ na $R(k)-1$ wierzchołkach; dołączenie dowolnego
  wierzchołka tworzy $K_k$.
- **$t$-odporne:** każde kolorowanie bez $K_k$ w odległości $t$ przekolorowań jest nadal nasycone.
- **Cyrkulacyjne:** kolorowanie $\mathbb Z_n$, którego kolor zależy tylko od różnicy wierzchołków.
- **SAT / CEGAR:** solver spełnialności boolowskiej używany w pętli sterowanej kontrprzykładami.
