# Praca 2 przystępnym językiem

*Przystępne omówienie pracy „Potęgi splotowe ciągu logarytmicznie wklęsłego są logarytmicznie wklęsłe względem
rozkładu ujemnego dwumianowego” ([`main-pl.pdf`](main-pl.pdf); oryginał angielski [`main.pdf`](main.pdf)). Praca
jest wersją roboczą: nie była recenzowana, nie została wysłana do czasopisma ani opublikowana w arXiv. Angielska
wersja tego tekstu: [`plain-language.md`](plain-language.md).*

## Ciągi gładkie, o jednym szczycie

Ciąg liczb nieujemnych $u_0,u_1,u_2,\dots$ jest **logarytmicznie wklęsły**, jeśli kwadrat każdego wyrazu jest co
najmniej równy iloczynowi jego dwóch sąsiadów: $u_i^2\ge u_{i-1}u_{i+1}$. Równoważnie: iloraz każdego wyrazu przez
poprzedni nigdy nie rośnie. Taki ciąg rośnie i maleje gładko, ma jeden szczyt i żadnych dołków. Typowe przykłady
to współczynniki dwumianowe i prawdopodobieństwa rozkładu Poissona, a ciąg geometryczny $1,c,c^2,\dots$ to
przypadek graniczny, w którym wszystkie te ilorazy są równe.

Logarytmiczna wklęsłość jest użyteczna między innymi dlatego, że przetrwa dodawanie: suma dwóch niezależnych liczb
losowych o rozkładach logarytmicznie wklęsłych znów ma rozkład logarytmicznie wklęsły. W języku ciągów: **splot**
dwóch ciągów logarytmicznie wklęsłych jest logarytmicznie wklęsły.

**Względna logarytmiczna wklęsłość** porównuje rozkład $f$ z rozkładem odniesienia $g$: $f$ jest logarytmicznie
wklęsły względem $g$, jeśli iloraz $f_i/g_i$ jest logarytmicznie wklęsły. Przy rozkładzie geometrycznym jako
odniesieniu jest to zwykła logarytmiczna wklęsłość; przy dwumianowym lub Poissona to silniejsza własność, zwana
ultralogarytmiczną wklęsłością.

## Pytanie

W 2010 roku Yu zapytał, kiedy względna logarytmiczna wklęsłość przetrwa splot, i o ciekawe przypadki, w
których tak jest. Znane były dwa. Twierdzenie Liggetta obejmuje odniesienie dwumianowe, a twierdzenie Davenporta i
Pólyi obejmuje **rozkład ujemny dwumianowy** w przeciwnym kierunku. (Rozkład ujemny dwumianowy $\mathrm{nb}(N,r)$ to
rozkład sumy $N$ niezależnych liczb losowych o rozkładzie geometrycznym). Brakowało przypadku: czy suma
logarytmicznie wklęsłych liczb losowych jest logarytmicznie wklęsła względem rozkładu ujemnego dwumianowego?

## Wynik

**Twierdzenie 1.** Niech $f$ będzie logarytmicznie wklęsłym rozkładem na $0,1,2,\dots$ z $f_0>0$. Dodajmy $N$
niezależnych kopii. Rozkład sumy jest logarytmicznie wklęsły względem $\mathrm{nb}(N,r)$, dla każdej liczby
całkowitej $N\ge1$ i każdego $r$ między 0 a 1.

Jest też wersja kombinatoryczna. Weźmy logarytmicznie wklęsły ciąg $a$ z $a_0=1$ i rozważmy wszystkie sposoby
rozłożenia $j$ na $N$ uporządkowanych nieujemnych składników. Każdemu rozkładowi nadajmy wagę
$a_{X_1}a_{X_2}\cdots a_{X_N}$, gdzie $X_m$ to jego składniki. Wtedy **średnia waga** jest logarytmicznie wklęsła
względem $j$. **Twierdzenie 2** dodaje, że jest też logarytmicznie wklęsła względem $N$, a cała tablica średnich
ma silniejszą własność łączną (jest „całkowicie dodatnia rzędu drugiego”).

Konkretny przypadek: policzmy sposoby zapisania $j$ jako uporządkowanej sumy $N$ składników, z których każdy jest
między 0 a $q$. Jako odsetek wszystkich uporządkowanych rozkładów $j$ na $N$ składników ta liczba jest
logarytmicznie wklęsła względem $j$ i względem $N$.

## Dlaczego to działa

Dowód buduje losowy rozkład po jednej jednostce, jak urna Pólyi: każda nowa kula trafia do pudełka z
prawdopodobieństwem proporcjonalnym do jego zawartości powiększonej o jeden. Waga każdego pudełka zmienia się w
sposób zależny tylko od jego własnej zawartości. Lemat złożony z dwóch części porównuje powstające rozkłady w „porządku ilorazu
wiarygodności”, a trzy nierówności wynikają z tych porównań.

## Założenia są potrzebne

- **$N$ musi być liczbą całkowitą.** Dla $N=3/2$ teza już nie zachodzi.
- **Kopie muszą być identyczne.** Dla dwóch różnych rozkładów geometrycznych iloraz jest logarytmicznie
  *wypukły*, a nie wklęsły, więc wersja z różnymi składnikami jest fałszywa.

## Czego praca nie twierdzi

- Odpowiada na jeden naturalny przypadek otwartego problemu Yu (jego równanie 2.9), a nie na problem ogólny.
- Dowody są ręczne. Sprawdzenie komputerowe w dokładnej arytmetyce (23 400 przypadków oraz 22 315 sprawdzonych
  niezależnie) nie znalazło żadnego naruszenia; potwierdza ono wyniki, ale nie jest częścią dowodu.
- Przegląd literatury nie znalazł wcześniejszego sformułowania tego wyniku. Środowisko zajmujące się tymi pytaniami
  jest małe, więc wynik mógłby się jeszcze znaleźć w jakiejś pracy dyplomowej lub referacie.
- Praca nie była recenzowana.

## Słowniczek

- **Rozkład:** lista prawdopodobieństw wartości $0,1,2,\dots$ liczby losowej.
- **Splot:** działanie dające rozkład sumy niezależnych liczb losowych.
- **Rozkład geometryczny i ujemny dwumianowy:** liczba porażek przed pierwszym sukcesem w powtarzanych próbach ma
  rozkład geometryczny; liczba porażek przed $N$-tym sukcesem ma rozkład ujemny dwumianowy.
- **Porządek ilorazu wiarygodności:** jeden rozkład jest „większy” od drugiego, jeśli iloraz ich prawdopodobieństw
  rośnie wraz z wartością.
