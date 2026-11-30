# Praca 3 przystępnym językiem

*Przystępne omówienie pracy „Wielomiany o pierwiastkach odchylonych o co najwyżej 45° od ujemnej półosi mają
wypukłe ilorazy współczynników” ([`main-pl.pdf`](main-pl.pdf); oryginał angielski [`main.pdf`](main.pdf)). Praca
jest wersją roboczą: nie była recenzowana, nie została wysłana do czasopisma ani opublikowana w arXiv. Angielska
wersja tego tekstu: [`plain-language.md`](plain-language.md).*

## Współczynniki a położenie pierwiastków

Weźmy wielomian o dodatnich współczynnikach $p(t)=p_0+p_1t+\dots+p_dt^d$. Jego **ilorazy współczynników** to
$\rho_k=p_{k-1}/p_k$, przy czym $\rho_0=0$. Wiele klasycznych własności współczynników to stwierdzenia o tych
ilorazach:

- współczynniki są **logarytmicznie wklęsłe** (rosną i maleją gładko, z jednym szczytem) dokładnie wtedy, gdy
  ilorazy rosną;
- są **ultralogarytmicznie wklęsłe**, co jest własnością silniejszą, dokładnie wtedy, gdy rośnie $\rho_k/k$;
- jeśli wszystkie pierwiastki $p$ są rzeczywiste, **nierówności Newtona** dają znacznie silniejszą
  kontrolę.

Ponieważ współczynniki są dodatnie, żaden pierwiastek nie jest dodatnią liczbą rzeczywistą. Pierwiastki leżą gdzie
indziej na płaszczyźnie zespolonej, a ich położenie decyduje o tym, jak dobrze zachowują się współczynniki.
Najlepszy przypadek to wszystkie pierwiastki na ujemnej półosi rzeczywistej. W 2011 roku Bahls, Devitt-Ryder i
Nguyen pokazali, że do logarytmicznej wklęsłości wystarczą już pierwiastki odchylone o co najwyżej 60° od ujemnej
półosi.

## Wynik

**Twierdzenie 1.1.** Jeśli każdy pierwiastek $p$ jest odchylony o co najwyżej 45° od ujemnej półosi
rzeczywistej, to ilorazy $\rho_0,\rho_1,\dots,\rho_d$ tworzą ciąg **wypukły**: każdy przyrost jest co najmniej tak
duży jak poprzedni. Praca nazywa tę własność **ilorazową wypukłością** (RC).

**Stwierdzenie 1.2.** Kąta 45° nie da się powiększyć: dla każdego kąta między 45° a 90° istnieje wielomian
kwadratowy o pierwiastkach pod tym kątem, którego ilorazy nie są wypukłe.

Ilorazowa wypukłość leży między znanymi własnościami:

$$\text{pierwiastki rzeczywiste}\ \Rightarrow\ \text{RC}\ \Rightarrow\ \text{ultralogarytmiczna wklęsłość}\ \Rightarrow\ \text{logarytmiczna wklęsłość},$$

a każda implikacja jest ścisła. Wynik to więc twierdzenie o 60° i logarytmicznej wklęsłości przeniesione o poziom
wyżej: węższy kąt daje silniejszą własność.

## Dlaczego to działa

Każdy taki wielomian jest iloczynem prostych czynników: czynnika liniowego $t+r$ dla każdego pierwiastka
rzeczywistego i czynnika kwadratowego dla każdej pary pierwiastków zespolonych. Dowód zaczyna od stałej 1 i
dołącza czynniki po jednym, pokazując, że każdy krok zachowuje wypukłość ilorazów.

- **Czynniki liniowe:** krótki dowód ręczny.
- **Czynniki kwadratowe (pierwiastki w kącie 45°):** krok sprowadza się do skończenie wielu nierówności
  wielomianowych. Komputer sprawdza je w dokładnej arytmetyce, zapisując każdą jako wielomian bez ujemnych
  współczynników („certyfikat”). Dla kontroli to samo sprawdzenie *zawodzi*, gdy warunek 45° osłabić do 60° albo
  pominąć założenie wypukłości, co pokazuje, że certyfikat naprawdę korzysta z obu.

## Hipoteza

Praca stawia hipotezę, że iloczyn **dowolnych** dwóch wielomianów ilorazowo wypukłych jest ilorazowo wypukły.
Główne twierdzenie byłoby wtedy krótkim wnioskiem. Przesłanki:

- hipoteza jest udowodniona, znów dokładnym certyfikatem komputerowym, gdy jeden z czynników ma stopień co
  najwyżej 3;
- 20 000 losowych par i 3 000 losowych trójek nigdy jej nie złamało;
- celowe poszukiwanie kontrprzykładów (1 920 przebiegów optymalizacji, stopnie do 9) nie znalazło żadnego.

## Czego praca nie twierdzi

- Krok kwadratowy to certyfikat sprawdzony komputerowo, a nie dowód ręczny. Recenzent może poprosić o argument
  czytelny dla człowieka; dostarczyłby go dowód hipotezy.
- Hipoteza nie jest udowodniona; wspierają ją powyższe przesłanki.
- Praca nie była recenzowana.

## Słowniczek

- **Pierwiastek (zero):** wartość $t$, dla której $p(t)=0$; może być liczbą zespoloną.
- **Odchylony o co najwyżej 45° od ujemnej półosi:** kierunek pierwiastka, patrząc od 0, tworzy z ujemną półosią
  rzeczywistą kąt co najwyżej 45°.
- **Ciąg wypukły:** ciąg, którego kolejne różnice nigdy nie maleją.
- **Certyfikat:** skończone obliczenie, które, jeśli się powiedzie, dowodzi nierówności; tutaj przez wskazanie
  wielomianu o samych nieujemnych współczynnikach.
