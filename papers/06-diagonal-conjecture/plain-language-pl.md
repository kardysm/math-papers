# Praca 6 przystępnym językiem

*Przystępne omówienie pracy „Dwie uwagi o hipotezie diagonalnej dla liczb Ramseya”
([`main-pl.pdf`](main-pl.pdf); oryginał angielski [`main.pdf`](main.pdf)). Praca jest wersją roboczą: nie była
recenzowana, nie została wysłana do czasopisma ani opublikowana w arXiv. Angielska wersja tego tekstu:
[`plain-language.md`](plain-language.md).*

## Liczby Ramseya

Wyobraźmy sobie przyjęcie. Każde dwie osoby albo się znają, albo nie. Twierdzenie Ramseya mówi, że na
dostatecznie dużym przyjęciu zawsze znajdzie się albo grupa $s$ osób, które znają się nawzajem, albo grupa $t$
osób, z których żadne dwie się nie znają. **Liczba Ramseya $R(s,t)$** to najmniejsza liczba gości, która to
gwarantuje.

Klasyczny przykład to $R(3,3)=6$. Wśród dowolnych 6 osób są 3 wzajemni znajomi albo 3 osoby wzajemnie sobie obce.
Przy 5 osobach może tak nie być.

Liczby Ramseya rosną bardzo szybko i niezwykle trudno je obliczyć. Nikt nie zna dokładnej wartości $R(5,5)$;
wiadomo, że wynosi co najmniej 43. Wiadomo, że liczby „zrównoważone” $R(k,k)$ rosną wykładniczo, mniej więcej
jak $b^k$, gdzie podstawa $b$ leży gdzieś między około 1,414 a 3,8.

- Dolny koniec, $\sqrt2\approx1{,}414$, to ograniczenie Paula Erdősa z 1947 roku, uzyskane z losowych przyjęć.
  **Od tamtej pory nikt nie poprawił tej podstawy.**
- Górny koniec spadł z 4 (Erdős i Szekeres, 1935) do około 3,8 w ostatnich pracach.

## Hipoteza diagonalna

Ustalmy sumę $s+t$, na przykład $s+t=10$, i porównajmy pary $(5,5)$, $(4,6)$ i $(3,7)$. **Hipoteza diagonalna**
Lianga, Radziszowskiego i Xu (2019) mówi, że para zrównoważona wymaga największego przyjęcia, a liczby maleją,
gdy para staje się bardziej nierówna:

$$R(s,t)\ \ge\ R(s-1,\,t+1)\qquad\text{dla } 3\le s\le t.$$

Na przykład $R(5,5)\ge43$, a $R(4,6)\le40$. Hipoteza jest udowodniona dla $s$ równego 3 lub 4 oraz w kilku
przypadkach z $s=5$. Otwarte jest już porównanie $R(6,6)$ z $R(5,7)$.

## Pierwsza uwaga: dla par bardzo nierównych hipoteza jest prawdziwa

**Twierdzenie 2.** Dla każdego ustalonego $s$ hipoteza zachodzi, gdy tylko $t$ jest dostatecznie duże.

Dlaczego: preprint Bradača z 2026 roku pokazuje, że $R(s,t)$ rośnie co najmniej mniej więcej tak szybko jak
$t^{s-1}$, z dokładnością do czynników logarytmicznych. Ograniczenie Erdősa i Szekeresa z 1935 roku pokazuje, że
$R(s-1,t+1)$ rośnie co najwyżej jak $t^{s-2}$. Dodatkowa potęga $t$ zawsze w końcu wygrywa, więc dla dużych $t$
większa jest lewa strona.

Argument ma dwie linijki. Wcześniej nie był możliwy, bo starsze ograniczenia dolne rosły za wolno: najlepsze z
nich, Bohmana i Keevasha, rozstrzygało tylko przypadki $s\le4$, które były już znane. Bradač podaje, że krok,
dzięki któremu jego ograniczenie jest dość silne, znalazł wewnętrzny model OpenAI.

Ograniczenia: praca nie mówi, *jak* duże musi być $t$, bo stała Bradača nie jest jawna. Ten argument nigdy też
nie dociera do par zrównoważonych.

## Druga uwaga: blisko równowagi hipoteza jest tak trudna jak problem sprzed 80 lat

**Twierdzenie 3.** Jeśli hipoteza zachodzi dla wszystkich par z $t\le1{,}366\,s$ (par niezbyt nierównych), to
zrównoważone liczby Ramseya rosną co najmniej jak $1{,}4498^k$, czyli szybciej niż $\sqrt2^{\,k}\approx1{,}414^k$
z ograniczenia Erdősa.

Dlaczego: hipoteza pozwala przejść od pary zrównoważonej $(k,k)$, przy stałej sumie, do pary nierównej, a liczba
po drodze może tylko maleć:

$$R(k,k)\ \ge\ R(k-1,k+1)\ \ge\ R(k-2,k+2)\ \ge\ \dots$$

Dla par nierównych Bradač udowodnił silne ograniczenia dolne, a łańcuch przenosi je z powrotem na $R(k,k)$. Gdy
zatrzymamy się za wcześnie, ograniczenie Bradača jest słabe, bo para jest wciąż prawie zrównoważona. Gdy pójdziemy
za daleko, mniejsza współrzędna pary, $s$, robi się za mała. Najlepszy punkt zatrzymania to stosunek
$(1+\sqrt3)/2\approx1{,}366$, który daje podstawę $2^{4-2\sqrt3}\approx1{,}4498$.

Co to oznacza:

- **Udowodnienie** hipotezy na tym pasie poprawiłoby ograniczenie dolne, które stoi od 1947 roku. Hipoteza blisko
  równowagi jest więc co najmniej tak trudna jak ten słynny problem, co może tłumaczyć, dlaczego dotąd opiera się
  dowodom.
- **Obalenie** jej wynikałoby z pokazania, że $R(k,k)\le1{,}4498^k$ dla nieskończenie wielu $k$.

## Sam krok zrównoważony nie wystarcza

Można by liczyć, że wystarczy sam krok zrównoważony $R(t,t)\ge R(t-1,t+1)$. Tak nie jest. Praca konstruuje
„fałszywą” funkcję Ramseya, która spełnia ten krok oraz ograniczenia dolne Bradača i Ma, Shena i Xie. Dla małych
wartości (do 121) spełnia też klasyczne ograniczenia górne Erdősa–Szekeresa i Walkera. Mimo to na przekątnej
rośnie tylko jak $\sqrt2^{\,k}$. Argument potrzebuje więc całego pasa, a nie tylko kroku diagonalnego.

## Tylko konstrukcja Bradača jest dość silna

Argument potrzebuje ograniczenia dolnego dla par nierównych, które jest wyraźnie lepsze od tego, co dają losowe
przyjęcia. Praca sprawdza alternatywy:

- Zwykła metoda losowa (metoda pierwszego momentu) nic nie daje: w najlepszym razie odtwarza $\sqrt2$.
- Poprawa Ma, Shena i Xie to mniej niż $10^{-19}$ tego, czego potrzeba.
- Dwie inne niedawne poprawy (Hunter–Milojević–Sudakov oraz Lin–Niu) nie dają jawnego zysku blisko równowagi.

## Czego praca nie twierdzi

- Nie dowodzi hipotezy blisko równowagi i nie poprawia ograniczenia Erdősa z 1947 roku. Twierdzenie 3 jest
  warunkowe: *jeśli* hipoteza zachodzi na pasie, *to* ograniczenie się poprawia.
- Oba wyniki zależą od preprintu Bradača, który nie był recenzowany. 26 listopada 2026 r. był nadal w wersji 3.
  Dla s ≥ 5 pierwszy wynik wynika też z dwóch preprintów OpenAI z września 2026 r., które również nie były
  recenzowane.
- Liczby z pracy sprawdza skrypt [`checks/counterexamples.py`](checks/counterexamples.py) w arytmetyce
  50-cyfrowej.

## Słowniczek

- **Ograniczenie dolne, ograniczenie górne:** udowodnione „co najmniej” i „co najwyżej”.
- **Podstawa:** jeśli wielkość rośnie jak $b^k$, to $b$ jest jej podstawą. Podniesienie podstawy z 1,414 do 1,4498
  to duża poprawa, bo różnica mnoży się z każdym krokiem $k$.
- **Preprint:** praca udostępniona publicznie przed recenzją.
