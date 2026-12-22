# Fakturnik

Program dla Windows do tworzenia i drukowania rachunków i faktur oraz do przechowywania
wrzuconych dokumentów (faktury kosztowe, skany), dla gabinetu zwolnionego z VAT
(usługi medyczne, art. 43 ust. 1 pkt 19 ustawy o VAT).

## Pobranie i instalacja

**Instalator (zalecany):** https://github.com/OnlineKot/Fakturnik/releases/latest/download/FakturnikSetup.exe
Wymaga uprawnień administratora (Windows zapyta raz, przy instalacji) i daje najmocniejszą ochronę:
- program trafia do `Program Files`, więc zwykłe konto ani żaden program uruchomiony na nim nie może
  go zmienić ani usunąć,
- **odinstalowanie wymaga hasła Fakturnika**, a dane i kopie zostają na dysku także po odinstalowaniu,
- działa **usługa kopii** (Harmonogram zadań, konto SYSTEM): co godzinę i po każdym starcie komputera
  kopiuje dane do `C:\ProgramData\Fakturnik\kopie`, skąd można je przywrócić, ale nie da się ich
  usunąć bez uprawnień administratora; ta sama usługa instaluje aktualizacje,
- skrót w Menu Start (opcjonalnie na pulpicie) i start w tle razem z Windows.
Instalator sam usuwa poprzednią wersję zainstalowaną bez administratora; dane zostają.

**Wersja przenośna:** https://github.com/OnlineKot/Fakturnik/releases/latest/download/Fakturnik.exe

Python i inne programy są spakowane do środka pliku, więc nic więcej nie trzeba instalować.
Przy pierwszym uruchomieniu Windows SmartScreen może pokazać ostrzeżenie (program nie jest
podpisany certyfikatem): „Więcej informacji” → „Uruchom mimo to”.

### Norton i inne antywirusy

Program jest zbudowany tak, żeby nie wyglądał podejrzanie dla antywirusów: plik ma wpisanego
wydawcę i wersję, nie jest kompresowany UPX-em i nie instaluje sterowników. Niskopoziomowy hak
klawiatury zakłada tylko na czas pokazanej zasłony ekranu (do odczytu spacji lub PIN-u) i zdejmuje
go zaraz po jej zamknięciu. Mimo to nowe, niepodpisane programy bywają przez Nortona oznaczane
z ostrożności („mała liczba użytkowników”, SONAR/heurystyka). Żeby Norton przestał zwracać uwagę
na Fakturnika:

1. **Przywróć plik, jeśli już go schował:** Norton → **Bezpieczeństwo** → **Historia** → z listy
   wybierz „Kwarantanna” lub „SONAR”, zaznacz Fakturnik → **Opcje** → **Przywróć i wyklucz ten plik**.
2. **Dodaj wykluczenie na stałe:** Norton → **Ustawienia** (ikona koła zębatego) → **Antywirus** →
   zakładka **Skanowania i zagrożenia** →
   - **Elementy wykluczane ze skanowania** → *Konfiguruj* → **Dodaj foldery** → dodaj:
     - `C:\Program Files\Fakturnik`
     - `C:\ProgramData\Fakturnik`
   - **Elementy wykluczane z wykrywania Auto-Protect, SONAR i Pobierania** → *Konfiguruj* →
     **Dodaj foldery** → dodaj te same dwa foldery (to wyłącza też ostrzeżenia heurystyczne SONAR
     i przy pobieraniu aktualizacji).
   Zatwierdź **Zastosuj**. Wyklucz całe foldery, a nie pojedynczy plik — przy aktualizacji powstaje
   nowy `Fakturnik.exe`, więc wykluczenie samego pliku przestałoby działać.
3. **Zgłoś fałszywy alarm** na https://submit.norton.com (wybierz „Dispute / false positive”).
   Norton zwykle zdejmuje oznaczenie w ciągu kilku dni, co pomaga wszystkim użytkownikom i działa
   lepiej niż samo wykluczenie na jednym komputerze.

#### Microsoft Defender (wbudowany w Windows) — żeby nie blokował instalacji ani Fakturnika

Najprościej z samego programu: **Kontrola komputera** (menu ikony przy zegarze → „Kontrola
komputera…”) → przycisk **„Wyjątek w Defenderze”**. Program doda foldery Fakturnika (program i dane)
do wykluczeń Microsoft Defender — pojawi się tylko okno Windows „Kontrola konta użytkownika”, w którym
trzeba kliknąć **Tak**. To **nie wyłącza** ochrony komputera: Defender dalej sprawdza wszystko inne,
jedynie przestaje blokować własne foldery Fakturnika.

Ręcznie (to samo): **Zabezpieczenia Windows** → **Ochrona przed wirusami i zagrożeniami** →
*Zarządzaj ustawieniami* → **Wykluczenia** → **Dodaj wykluczenie** → **Folder** → dodaj:
   - folder programu (np. `C:\Program Files\Fakturnik`),
   - folder danych: wpisz w pasku adresu `%AppData%\Fakturnik` i zatwierdź.

Gdyby Defender zablokował sam instalator przy pobieraniu: **Zabezpieczenia Windows** →
**Ochrona przed wirusami i zagrożeniami** → **Historia ochrony** → zaznacz `FakturnikSetup.exe` →
**Akcje** → **Zezwalaj**. Bitdefender/ESET/Avast: szukaj „Wyjątki” lub „Wykluczenia”.

#### Całkowite usunięcie Nortona (jeśli i tak przeszkadza)

Norton to osobny program — Fakturnik go nie instaluje i nie może go sam odinstalować. Żeby usunąć go
w całości:

1. **Windows** → **Ustawienia** → **Aplikacje** → **Zainstalowane aplikacje** → znajdź „Norton”
   (np. „Norton 360”, „Norton Security”) → **…** → **Odinstaluj** i potwierdź.
2. Norton często zostawia resztki — po restarcie komputera pobierz i uruchom oficjalne narzędzie
   **Norton Remove and Reinstall** ze strony producenta (support.norton.com → „Norton Remove and
   Reinstall tool”), wybierz **Remove only** i uruchom ponownie komputer.
3. Po usunięciu Nortona ochronę automatycznie przejmuje wbudowany **Microsoft Defender** (nie trzeba
   nic instalować) — wtedy wystarczy dodać wyjątek jak wyżej.

Uwaga: usunięcie dowolnego antywirusa to decyzja użytkownika i zmniejsza ochronę komputera. Fakturnik
niczego nie odinstalowuje za Ciebie ani nie wyłącza ochrony — podpowiada tylko, jak dodać wyjątek.

Ostrzeżenia znikają całkowicie dopiero po podpisaniu programu certyfikatem Code Signing
(płatny, np. Certum, albo darmowy dla otwartych projektów przez SignPath).

## Co potrafi

- **Ustawienia wydruku w programie** przed każdym drukiem (F5 lub Ctrl+P): drukarka, liczba
  egzemplarzy, oryginał i kopia, data wydruku, PESEL oraz opcje sterownika drukarki
  (np. dwustronnie). Okno można wyłączyć w Ustawieniach, wtedy drukuje od razu. Zapis do PDF.
- **Numeracja** `nr/miesiąc/rok` (np. `3/10/2026`): program pamięta kolejny numer
  w każdym miesiącu; numer można poprawić ręcznie.
- **Podpowiedzi nazwisk** dopiero po wpisaniu 2 liter (bez listy „ostatnio”, żeby nikt przy biurku
  nie zobaczył nazwisk innych pacjentów).
- **Szybkie usługi**: przyciski z nazwą i ceną.
- **Rachunek albo faktura**: przełącznik przy każdym nowym dokumencie. Faktury mają osobną
  numerację `FV/nr/miesiąc/rok` (format do zmiany w Ustawieniach).
- **Kompletne faktury** (art. 106e ustawy o VAT): data wystawienia i wykonania usługi, kolejny numer,
  dane i NIP sprzedawcy i nabywcy, nazwa usługi, jednostka miary, ilość, cena jednostkowa, wartość,
  zestawienie według stawki (zw, VAT 0,00), kwota do zapłaty (też słownie), podstawa zwolnienia z VAT,
  sposób płatności i termin przelewu (liczba dni w Ustawieniach) z numerem konta. Program nie wystawi
  faktury, jeśli brakuje obowiązkowych danych (np. NIP gabinetu albo adresu nabywcy), i powie, czego brakuje.
- **Faktura korygująca** (art. 106j): w Historii zaznacz fakturę → „Korekta”, popraw pozycje i podaj
  przyczynę. Wydruk zawiera numer i datę korygowanej faktury, przyczynę, pozycje przed i po korekcie
  oraz kwotę do zwrotu lub dopłaty. Korekty mają własną numerację `KOR/nr/miesiąc/rok`, a sumy
  przychodów uwzględniają różnicę.
- **Pliki**: wrzucanie PDF-ów i zdjęć (przycisk albo przeciągnięcie na okno) z datą, rodzajem
  (faktura kosztowa, dokument pacjenta…), pacjentem lub kontrahentem i opisem; wyszukiwanie po
  roku, miesiącu, rodzaju i nazwisku; podgląd, drukowanie, zapis kopii. Pliki są przechowywane
  zaszyfrowane (AES-256), a podmiana pliku poza programem jest wykrywana.
- **Kartoteka pacjentów**: program pamięta pacjentów (także dodanych ręcznie, bez dokumentu);
  okno „Wybierz…” pozwala wyszukać, dodawać, poprawiać
  i usuwać pacjentów (usuwanie z hasłem; wystawione dokumenty zostają bez zmian).
- **Edycja rachunków i faktur**: numer zostaje, każda poprzednia wersja trafia do historii zmian
  (z opisem, co poprawiono), a podgląd pokazuje datę poprawki. Edycja wymaga hasła.
- **Własny podgląd dokumentu**: strony A4, powiększanie (Ctrl +/–), druk, PDF i edycja.
- **Automatyczna blokada** po dowolnej liczbie minut bezczynności (1–240, do ustawienia w Ustawieniach).
- **Tylko szybkie wyszukiwanie**: Historia, Pliki i lista pacjentów nie pokazują niczego, dopóki nie
  wpiszesz nazwiska, numeru lub PESEL; pełną listę pokazuje „Pokaż wszystko” po podaniu hasła.
- **Wybór pacjenta** z listy wszystkich pacjentów (przycisk „Wybierz…” lub F2), alfabetycznie
  po nazwisku, z wyszukiwaniem po nazwisku, imieniu lub PESEL; dane pacjenta wpisują się same.
- **Sprawdzanie numerów**: PESEL i NIP nabywcy oraz NIP i numer konta gabinetu są sprawdzane
  sumą kontrolną, więc literówka nie trafi na dokument.
- **Lista usług** (same nazwy, bez cen) edytowana w tabeli (dodawanie, usuwanie, kolejność).
- **Przychody na osobnej karcie**, domyślnie zasłonięte (pacjent przy biurku nie widzi zarobków):
  kwoty, wykres 12 miesięcy i ostatnie dokumenty pokazują się po kliknięciu i haśle,
  a po wyjściu z zakładki znów się chowają.
- **Dwa tryby wystawiania**: prowadzący (krok po kroku: pacjent, usługi, sprawdź i drukuj)
  i zaawansowany (wszystko w jednym oknie); przełącznik jest zawsze widoczny nad formularzem.
- **Kreator pierwszego uruchomienia**: dane gabinetu (ze sprawdzaniem NIP i konta), hasło
  (obowiązkowe, ze wskaźnikiem siły), lista usług, tryb pracy i integracja z Windows.
  Program startuje bez żadnych wpisanych danych.
- **Działanie w tle**: ikona obok zegara, zamknięcie okna chowa program, start razem z Windows,
  jedna działająca kopia (kolejne uruchomienie otwiera okno). Wyłączenie programu wymaga hasła.
- **Ochrona przed przejęciem**: okna programu (także okno hasła) są niewidoczne dla zrzutów
  i nagrań ekranu innych programów, np. narzędzi AI „sterujących komputerem” i programów zdalnego
  dostępu (można wyłączyć w Ustawieniach, np. na czas zdalnej pomocy). Program nie ma żadnego
  zdalnego dostępu ani interfejsu dla innych aplikacji; jedyne polecenia z zewnątrz to „pokaż okno”
  i „dodaj plik” (sprawdzane), a każda ważna operacja wymaga hasła. Uwaga: program działający
  z uprawnieniami administratora może zawsze więcej niż zwykła aplikacja, dlatego hasło i
  szyfrowanie są tu najważniejszą ochroną.
- **Windows**: po restarcie komputera przez aktualizację Windows program wraca sam (w tle),
  przy wyłączaniu komputera zamyka się poprawnie (zapis i kopia danych), ma własną ikonę na
  pasku zadań i w powiadomieniach.
- **Menu prawego przycisku**: „Dodaj do Fakturnika” przy plikach PDF i zdjęciach w Eksploratorze.
- **Strażnik integralności** (co minutę): wykrywa zmieniony lub usunięty plik danych i odtwarza go
  z aktualnych danych programu, przywraca usunięte pliki z kopii, sprawdza dziennik logowań.
- **Hasło chroni**: ustawienia (zablokowane do odblokowania), przychody, usuwanie plików,
  anulowanie dokumentów, przywracanie kopii, eksport odszyfrowany i wyłączenie programu.
- **Podgląd wydruku na żywo** przy wystawianiu dokumentu. Skróty: Ctrl+N nowy dokument,
  F5 / Ctrl+P drukuj, F2 wybór pacjenta.
- **Historia** z wyszukiwaniem po nazwisku, imieniu, numerze lub PESEL (bez względu na polskie
  znaki) i filtrami **rok** i **miesiąc**; podsumowanie wyników z podziałem na gotówkę, kartę i przelew.
- **Zestawienie wyników** (np. za miesiąc, dla księgowej): drukowanie, zapis do PDF i do Excela (CSV).
- **Kod QR do przelewu** na fakturach i rachunkach płatnych przelewem (rekomendacja Związku Banków
  Polskich): nabywca skanuje go aplikacją banku, a numer konta, kwota, odbiorca i tytuł wpisują się same.
- **Zamknięcie dnia** (Historia albo menu ikony obok zegara): raport dzisiejszego utargu z podziałem
  na gotówkę, kartę i przelew, z listą dokumentów i miejscem na przeliczoną gotówkę z kasy.
- **Duplikat**: ponowny wydruk jest oznaczony „duplikat z dnia …”.
- **Data wydruku i wygenerowania** na dokumentach i zestawieniach: każdą można włączyć lub wyłączyć
  w Ustawieniach → Drukowanie.
- **Anulowanie dokumentu** z powodem: dokument zostaje w historii (przekreślony, z adnotacją
  na wydruku), nie liczy się do sum, a jego numer nie jest używany ponownie.
- „Użyj jako wzór”: nowy dokument na podstawie starego.
- **Hasło i szyfrowanie**: klucz z hasła przez Argon2id (128 MiB pamięci na próbę, zalecenie RFC 9106),
  dane szyfrowane podwójnie: AES-256-GCM, a na nim ChaCha20-Poly1305 (dwa niezależne klucze).
  Pliki ze starszych wersji przechodzą na nowe szyfrowanie przy pierwszym otwarciu hasłem. Automatyczna blokada po ustawionym czasie bezczynności,
  rosnące opóźnienie po błędnych hasłach. Zapomnianego hasła nie da się odzyskać.
- **Trzy niezależne kopie, robione cały czas**:
  1. `Dokumenty\Fakturnik\kopie`: co 10 minut, gdy dane się zmieniły, i przy zamknięciu (30 dni),
  2. `C:\ProgramData\Fakturnik\kopie`: usługa systemowa co godzinę i po starcie komputera, chronione
     przed usunięciem; zostają wszystkie z ostatnich 7 dni, potem jedna dziennie przez rok i jedna
     miesięcznie bez końca,
  3. wybrany folder: pendrive, dysk sieciowy albo OneDrive (Ustawienia → Kopie zapasowe), co 10 minut.
  Kopie są zaszyfrowane tak samo jak dane (gdy ustawiono hasło). Stan wszystkich trzech widać
  w Ustawieniach.
- **Weryfikacja urządzenia** (Ustawienia → Komputer i urządzenie): dane i ich kopie otwierają się tylko
  na tym komputerze i tym koncie Windows. Klucz szyfrujący powstaje z hasła i sekretu urządzenia
  chronionego przez Windows (DPAPI), więc skradziony plik lub kopia nie otworzą się gdzie indziej nawet
  ze znanym hasłem. Na nowym komputerze potrzebny jest **kod odzyskiwania** (pokazywany przy włączaniu,
  do zapisania lub wydrukowania).
- **Migracja na nowy komputer**: „Przenieś na inny komputer” tworzy pakiet migracji (.fkopia z osobnym
  hasłem: wszystkie dokumenty, ustawienia i wrzucone pliki). Na nowym komputerze kreator ma przycisk
  „Przenieś dane z innego komputera”.
- **Stan bezpieczeństwa komputera**: Ustawienia pokazują, czy włączony jest Secure Boot, czy program
  zainstalowano z uprawnieniami administratora (z przyciskiem, który pobiera i uruchamia instalator)
  i czy codzienna praca odbywa się na zwykłym koncie Windows (zalecane). Przy wyłączonym Secure Boot
  program raz o tym przypomina. Sam program celowo działa bez uprawnień administratora: instalator
  i usługa kopii je mają, a codzienna praca z najmniejszymi uprawnieniami jest bezpieczniejsza
  (Windows nie pozwala też na autostart programów wymagających administratora).
- **Kontrola komputera przy każdym uruchomieniu** (także przy starcie Windows, gdy program startuje w tle):
  hasło i szyfrowanie, oryginalność pliku programu (SHA-256 z wydania, sprawdzana też przez usługę
  przy starcie komputera i co godzinę), Secure Boot, instalacja z uprawnieniami administratora, praca
  usługi kopii, świeżość kopii, nienaruszony dziennik, weryfikacja urządzenia i rodzaj konta Windows.
  Wynik trafia do dziennika i do powiadomienia; szczegóły w oknie „Kontrola komputera” (Ustawienia
  albo menu ikony obok zegara). Ostrzeżenie można zignorować i przywrócić (pojedynczo lub wszystkie),
  a po sprawdzeniu naruszonego dziennika zacząć nowy (stary zostaje do wglądu).
- **Program nigdy nie podmienia się sam**: aktualizacje instaluje usługa systemowa (instalacja
  administratora) albo instalator po zgodzie administratora (okienko Windows), po sprawdzeniu SHA-256.
- **Własne powiadomienia** w rogu ekranu (także gdy okno jest schowane), w stylu programu; kliknięcie
  otwiera szczegóły (np. kontrolę komputera albo aktualizację). Domyślnie pokazują się tylko **ważne
  ostrzeżenia**: problem z danymi, zmiana pliku programu, zdalne połączenie z komputerem, nieudane próby
  odblokowania, niebezpieczny plik w Pobranych i niedostępna kopia zapasowa. Zwykłe powiadomienia
  (działanie w tle, dostępna aktualizacja, przypomnienia, koniec godzin pracy, minutnik, zamknięcie
  gabinetu) są wyciszone — program pracuje po cichu i nie rozprasza przy biurku.
- **Wspólny start z EndoDeck**: jeśli na komputerze jest zainstalowany EndoDeck (pulpit Ajazz w tym
  samym gabinecie), Fakturnik przy swoim starcie uruchamia go po cichu (schowany przy zegarze,
  `EndoDeck.exe --tray`). Gdy EndoDeck już działa, jego druga kopia sama się zamyka; gdy nie jest
  zainstalowany, Fakturnik po prostu to pomija.
- **Dziennik blokowania komputera**: blokada, odblokowanie, logowanie i wylogowanie Windows oraz
  połączenia zdalne trafiają do dziennika Fakturnika. Gdy komputer się blokuje, Fakturnik też.
  Nieudane próby odblokowania lub logowania do Windows (z dziennika zabezpieczeń, gdy program ma do
  niego dostęp) są zapisywane i zgłaszane powiadomieniem; połączenie zdalne zgłaszane od razu.
- **Konta asystentek**: każda loguje się własnym hasłem (bez nazwy użytkownika). Asystentka wystawia
  dokumenty, szuka w historii, drukuje i dodaje pliki; przychody i ustawienia są dla niej ukryte,
  a eksporty, anulowanie, edycja i korekty wymagają hasła właściciela. Każdy dokument zapamiętuje,
  kto go wystawił (kolumna w Historii, opcjonalnie na wydruku), a dziennik, kto co zrobił. Dane zostają
  zaszyfrowane: konto ma własny klucz, a usunięcie konta odbiera dostęp od razu.
- **Godziny pracy** (domyślnie wt 12–18, śr 10–17, czw 12–18, pt 8–14; do zmiany w Ustawieniach):
  przypomnienie przed końcem (z szybkim zamknięciem dnia), po godzinach wylogowanie asystentek
  (opcjonalnie wszystkich), a ponowne zalogowanie asystentki po godzinach tylko za zgodą właściciela.
  Ekran blokady pokazuje zegar, gabinet i najbliższe godziny pracy.
- **Zamykam gabinet** (przycisk w menu, w menu ikony obok zegara i w przypomnieniu o końcu godzin):
  podsumowanie dnia (dokumenty, gotówka, karta, przelew), opcjonalna kartka podsumowująca do druku,
  kopia zapasowa od razu i wylogowanie.
- **Narzędzia**: stoper, minutnik (szybkie 1–15 min, powiadomienie i dźwięk po czasie), kalkulator
- **Zasłona ekranu** (jak klasyczny wygaszacz): po ustawionym czasie bezczynności całego komputera (domyślnie 30 s, od 5 s do godziny; do wyłączenia w Ustawieniach → Bezpieczeństwo) wszystkie monitory robią się czarne, a logo gabinetu, nazwa gabinetu, zegar i data wolno jeżdżą po ekranie i odbijają się od krawędzi — bez napisów-instrukcji i bez efektów w tle. To też ochrona przed wypaleniem ekranu; po ustawionym czasie (domyślnie 10 min, „nigdy” do wyboru) obraz gaśnie i monitor się wyłącza, a w czerni program nie zużywa procesora. Zasłona znika domyślnie po jednym naciśnięciu spacji (sposób wyjścia można zmienić w Ustawieniach → Wygaszacz ekranu — np. na 5 spacji albo PIN). Podwójne kliknięcie myszą zawsze ją chowa (poza trybami z PIN-em lub hasłem), więc nie da się w niej utknąć. Spacje mogą być wolne (do 1,5 s przerwy), błąd można od razu poprawić nową serią, a klawisz naciśnięty przy zgaszonym ekranie tylko go budzi i nie liczy się do serii. Klawisze odbiera hak klawiatury Windows, więc spacje działają zawsze, niezależnie od tego, które okno ma fokus, i nie wpisują się do programu pod zasłoną. Nie pojawia się, gdy Windows jest zablokowany. Nie czyści schowka i nie wylogowuje; blokada hasłem działa niezależnie.
- **Tryb awaryjny**: gdy główne okno nie da się otworzyć, program nie znika z błędem, tylko pokazuje okno awaryjne: przeniesienie danych na inny komputer (pakiet .fkopia) i folder z kopiami. Szczegóły błędu trafiają do bledy.log.
- **Ustawienia deweloperskie** (5 kliknięć w numer wersji w Ustawieniach + hasło właściciela): tryb bez dodatkowych zabezpieczeń (weryfikacja urządzenia, ukrywanie przed nagrywaniem ekranu, wygaszacz, skaner Pobranych; hasło i szyfrowanie zostają), wyłączanie sprawdzania pliku programu (SHA-256), folder danych, plik błędów i ręczne sprawdzenie pliku programu. Pobierane aktualizacje są zawsze sprawdzane sumą SHA-256.
- **Sprawdzanie pliku programu bez fałszywych alarmów**: gdy usługa zainstalowała już nowszą wersję, a działa jeszcze poprzednia, plik zgodny z najnowszym wydaniem jest uznawany za oryginalny.
- **Przeniesienie danych na inny komputer** dostępne też z menu ikony przy zegarze i z Ctrl+K (asystentka potrzebuje hasła właściciela).
- **Odporność na aktualizację w trakcie pracy**: kod programu jest rozpakowywany przy starcie i nie jest doczytywany z pliku Fakturnik.exe, więc podmiana pliku przez usługę aktualizacji nie psuje działającego programu (wcześniej mogło to kończyć się błędem „zlib.error: incorrect header check”).
- **Tapety pulpitu** (Narzędzia → Tapety pulpitu oraz Ustawienia): pięć spokojnych wzorów w kolorach gabinetu, bez efektów — Morski (polecana), Logo na środku, Grafit (duży znak wodny na grafitowym tle), Jasny gabinet i Biel z logo — z ostrym logo gabinetu i jego nazwą, w rozdzielczości ekranu. Każdy monitor dostaje własną tapetę dopasowaną do swojej rozdzielczości i orientacji (Windows 8+), więc przy dwóch monitorach pionowy nie dostaje już obciętej, poziomej tapety — znak wodny jest wyśrodkowany, a nazwa (nawet długa) mieści się u dołu. Jedno kliknięcie ustawia tapetę, „Przywróć poprzednią tapetę” cofa zmianę.
- **Start razem z Windows**: instalator dopisuje autostart dla wszystkich kont komputera (a nie tylko dla konta administratora, który instalował) i zdejmuje ewentualne wyłączenie w „Aplikacjach autostartu”. Po uruchomieniu komputera od razu pokazuje się okno programu (opcja w Ustawieniach; wyłączona = tylko ikona przy zegarze).
- **Kod QR do strony** (Narzędzia): zapisujesz strony gabinetu (np. „Opinie Google”, „Strona gabinetu”, „Umów wizytę”), wybierasz jedną z listy, a „Pokaż na ekranie” wyświetla duży kod QR na cały ekran z nazwą gabinetu i strony — pacjent skanuje go telefonem. Esc, spacja albo kliknięcie zamyka. Przyjmowane są tylko adresy stron internetowych (http/https).
- **Wersja i build w Ustawieniach**: obok tytułu Ustawień numer wersji i buildu, a w sekcji Aktualizacje także data zbudowania i oznaczenie zmian (commit).
- **Skaner plików**: każdy plik dodawany do Plików jest sprawdzany przed zapisaniem. Zagrożenie = plik odrzucony, podejrzany = tylko po potwierdzeniu. Skaner rozpoznaje prawdziwy typ pliku po zawartości (program udający PDF, „faktura.pdf.exe”, ukryte znaki odwracające nazwę), aktywną zawartość w PDF (JavaScript, uruchamianie programów, załączniki), makra w dokumentach Office i programy ukryte w archiwach ZIP, a do tego pyta antywirus Windows (AMSI, czyli Microsoft Defender lub inny zgodny antywirus; gdy niedostępny — Defender z wiersza poleceń). Nowe pliki w folderze Pobrane są sprawdzane w tle, a przy problemie pojawia się ostrzeżenie (do wyłączenia w Ustawieniach → Bezpieczeństwo). W Narzędziach jest kafelek „Skaner plików” do sprawdzenia dowolnych plików albo całego folderu Pobrane z ostatnich 7 dni. Pliki nie są nigdzie wysyłane.
- **Wygaszacz ekranu — włączanie i wyłączanie**: osobna sekcja „Wygaszacz ekranu” w Ustawieniach, przełącznik w menu ikony przy zegarze oraz w szybkim wyszukiwaniu (Ctrl+K → „wygaszacz”).
- **Pancerne aktualizacje** (usługa systemowa): nowa wersja jest pobierana do osobnego folderu i sprawdzana sumą SHA-256, potem uruchamiana w trybie autotestu (wczytanie wszystkich modułów i bibliotek Qt, szyfrowanie, baza w folderze tymczasowym, wydruk w pamięci) — dopiero gdy autotest przejdzie, zastępuje działającą wersję. Po podmianie autotest jest powtarzany na zainstalowanym pliku; gdy się nie powiedzie, usługa od razu przywraca poprzednią wersję. Wadliwa wersja jest pomijana przez dobę, dwie aktualizacje nie ruszą naraz (blokada), a brak miejsca na dysku przerywa aktualizację przed pobraniem. Każdy krok trafia do usluga.log.
- **Pliki niezmienialne (archiwum)**: dodanych plików nie da się zmienić — są zaszyfrowane, oznaczone jako tylko do odczytu, a strażnik co chwilę porównuje ich zawartość na dysku ze skrótem SHA-256 zapisanym przy dodaniu; zmieniony poza programem plik jest od razu przywracany z kopii (i zapisany w dzienniku). Opisywanie i usuwanie plików jest domyślnie wyłączone; można je włączyć w ustawieniach deweloperskich (usuwanie dalej wymaga hasła).
- **Aktualizuj teraz** (Ustawienia → Aktualizacje, menu ikony przy zegarze, Ctrl+K): od razu sprawdza nową wersję, robi kopię danych, pobiera instalator, sprawdza jego SHA-256 i uruchamia go z prośbą o zgodę administratora — bez czekania na usługę, która instaluje aktualizacje co godzinę. Asystentka potrzebuje hasła właściciela.
- **Wystawione dokumenty w Plikach**: PDF każdego wystawionego rachunku, faktury i korekty trafia sam do Plików (rodzaj „Wystawiony dokument”, z datą i nabywcą), zaszyfrowany i niezmienialny jak inne pliki. Poprawka i anulowanie dodają nową wersję PDF, poprzednie zostają w archiwum. Dokumenty wystawione wcześniej program uzupełnia w tle po starcie; jest też przycisk „Uzupełnij wystawione” w Plikach. Anonimizacja RODO usuwa PDF-y z danymi osobowymi razem z danymi. Można to wyłączyć w Ustawieniach → Bezpieczeństwo.
- **Aktualizacje zawsze dochodzą**: gdy API GitHuba nie odpowiada (np. limit zapytań), program i usługa biorą numer najnowszej wersji ze zwykłej strony wydań i pobierają pliki ze stałych adresów. Zerwane pobieranie jest ponawiane (4 próby, z coraz dłuższą przerwą, na zmianę obiema drogami), zawsze z kontrolą SHA-256. Komputer nie musi działać cały czas: usługa rusza co godzinę, 5 minut po starcie, 2 minuty po zalogowaniu (Windows z „szybkim uruchamianiem” przy włączeniu nie robi prawdziwego startu) i 2 minuty po wybudzeniu ze snu; brakujące zadania usługa dopisuje sama. Strażnik w programie sprawdza co godzinę: jeśli usługa nie zainstaluje dostępnej wersji w ciągu 3 godzin pracy komputera (noc i uśpienie się nie liczą), pojawia się powiadomienie i pasek z „Aktualizuj teraz”.
- **Ustawienia zostają po aktualizacji**: wszystkie ustawienia (także te nigdy nie zmieniane) są zapisane w zaszyfrowanych danych, więc nowa wersja ze zmienionymi wartościami domyślnymi ich nie przestawi; nowe ustawienia dostają wartość domyślną tylko raz. Wyłączenie „Uruchamiaj razem z Windows” jest zapamiętane w rejestrze użytkownika i działa także po aktualizacji instalatorem (instalator odtwarza wspólny wpis autostartu, ale program po starcie z Windows sam się wtedy kończy).
- **PIN** (Ustawienia → Bezpieczeństwo → Ustaw PIN, każda osoba w Ctrl+K → „Ustaw mój PIN”): 4–6 cyfr do szybkiego odblokowania programu, zasłony ekranu oraz potwierdzania operacji właściciela, gdy program działa — PIN-em właściciela można m.in. odsłonić przychody (kwoty) i potwierdzać ważne operacje tak samo jak hasłem. Jedyny wyjątek: wejście do **Ustawień** zawsze wymaga pełnego hasła (PIN tam nie działa). PIN asystentki nie potwierdza operacji właściciela. PIN nie szyfruje danych, więc po uruchomieniu komputera zawsze potrzebne jest pełne hasło. Po 10 błędnych PIN-ach PIN-y przestają działać, dopóki ktoś nie zaloguje się pełnym hasłem. PIN-y są zapisane tylko jako skróty Argon2id w zaszyfrowanych danych; każde konto ma własny, a zbyt proste (1111, 1234) są odrzucane.
- **Odblokowanie zasłony** (Ustawienia → Wygaszacz ekranu): jedna spacja (domyślnie, zalecane — jedno naciśnięcie chowa zasłonę), dowolny klawisz (jak zwykły wygaszacz), 5 spacji, PIN (cyfry i Enter), 5 spacji, a potem PIN, albo spacja, a potem pełne hasło i Enter (polskie znaki i Shift działają). W trybach bez PIN-u i hasła dodatkowo podwójne kliknięcie myszą zawsze chowa zasłonę. Spacje i PIN odczytuje bezpośrednio stan klawiatury (GetAsyncKeyState), więc działają zawsze, niezależnie od tego, które okno ma fokus i czy antywirus zablokował hak klawiatury. Wpisywane znaki widać tylko jako małe, przygaszone kropki pod datą. Po 10 błędnych PIN-ach lub hasłach na zasłonie Windows się blokuje (Win+L), a program wymaga pełnego hasła.
- **Start cicho w tle**: po uruchomieniu komputera program nie wyskakuje oknem — uruchamia się obok zegara (ikona w zasobniku) i otwiera dopiero po kliknięciu (przy danych z hasłem pyta wtedy o hasło/PIN). Można to zmienić w Ustawieniach („Po uruchomieniu komputera pokaż okno programu”).
- **Delikatne animacje**: okna logowania i zasłony pojawiają się płynnie, a przełączanie zakładek oraz otwieranie z zasobnika łączy płynne pojawienie z subtelnym uniesieniem treści na miejsce (miękkie wygaszenie ruchu) — spokojnie i profesjonalnie, bez efekciarstwa; animacje są odporne na szybkie przełączanie (treść zawsze trafia dokładnie na miejsce).
- **Autostart zawsze włączony**: w Ustawieniach nie da się go wyłączyć (Fakturnik pilnuje danych), a program przy każdym starcie przywraca swój wpis, jeśli zniknął. Wyłączenia w Menedżerze zadań Windows program sam nie nadpisuje: Kontrola komputera pokazuje wtedy ostrzeżenie „Uruchamianie z Windows: wyłączone”, a przycisk „Włącz ponownie” przywraca autostart dla tego konta (wpis w dzienniku).
- **Własny napis na tapecie** (Narzędzia → Tapety pulpitu) i **osobny własny napis na zasłonie ekranu** (Ustawienia → Wygaszacz ekranu): np. telefon rejestracji albo „Gabinet zamknięty do 8:00”. Napis tapety jest pod nazwą gabinetu, napis zasłony pod zegarem i datą; są niezależne.
- **Hasło do resetu** (Ustawienia → Bezpieczeństwo): osobne hasło (min. 8 znaków) albo PIN (6–12 cyfr), które wpisane w oknie logowania pozwala ustawić nowe hasło właściciela, gdy zapomni się obecnego. Działa jak osobny klucz do danych (Argon2id 256 MiB, 4 przebiegi — zgadywanie PIN-u jest bardzo wolne) i przetrwa zmianę hasła; przy włączonej weryfikacji urządzenia działa tylko na tym komputerze. Reset jest zapisywany w dzienniku.
- **Lista usług bez wbudowanych cen**: program nie przechowuje żadnych stałych cen — na liście usług są wyłącznie nazwy. Kliknięcie usługi (albo wybór podpowiedzi przy wpisywaniu) dodaje tylko nazwę pozycji, a **cenę wpisujesz ręcznie przy każdym dokumencie**. Nazwy podpowiadają się z listy usług i z wcześniej wystawionych dokumentów.
- **„Nie mogę się zalogować” i „Zacznij od nowa”**: w oknie logowania przycisk „Nie pamiętam hasła” tłumaczy drogi powrotu (PIN/hasło do resetu, konto asystentki), a gdy ich nie ma — pozwala zacząć od nowa: stary plik danych jest odkładany na bok (…-STARE-data.db, zaszyfrowany, nieusuwany), a program uruchamia się ponownie jak przy pierwszym starcie. Okno logowania pojawia się z delikatną animacją.
- **„Nie pamiętam hasła”**: przycisk w oknie logowania tłumaczy, jak wrócić do programu (hasło/PIN do resetu, konto asystentki), a przerwa po błędach jest krótka (maksymalnie 30 s) i zaczyna się dopiero po kilku pomyłkach.
- **Błędne hasło nigdy nie zamyka programu**: po pomyłce okno logowania zostaje otwarte z komunikatem i licznikiem do kolejnej próby. Licznik błędów startuje od zera przy każdym uruchomieniu (dawne pomyłki się nie sumują), Esc nie zamyka ekranu blokady (tylko przycisk „Anuluj”), a po 10 błędach blokuje się sam komputer (Windows) — program czeka otwarty, więc po odblokowaniu Windows można próbować dalej.
- **Wyszukiwanie (Ctrl+K)**: zamyka się klawiszem Esc, spacją przy pustym polu albo kliknięciem poza oknem. Przy logowaniu i odblokowaniu można wpisać hasło albo PIN.
- **Błędne hasła**: coraz dłuższe przerwy po kolejnych błędach (do 5 minut) obowiązują także po ponownym uruchomieniu programu, a po 10 błędnych próbach hasła w oknie logowania komputer jest blokowany (Windows). Podczas przerwy okno pokazuje na żywo licznik „Odblokowanie za N s”.
- **Prywatność Windows** (Narzędzia → Prywatność Windows): jednym przyciskiem wyłącza analitykę i dane diagnostyczne, Copilota (Windows i Edge), Recall, reklamy i sugestie oraz historię aktywności — standardowymi zasadami grupy, dla konta od razu, dla całego komputera po zgodzie administratora (z usługą telemetrii DiagTrack). Pokazuje, co jest wyłączone, ma przycisk „Przywróć” i „Odinstaluj aplikację Copilot” oraz opis, jak to zrobić ręcznie. Sam Fakturnik nie ma analityki: łączy się tylko z GitHubem (aktualizacje) i z białą listą VAT (NIP).
- **Logo i nazwa gabinetu w menu**: na górze menu bocznego logo gabinetu (własne z Ustawień albo ząb gabinetu) i jego nazwa; na dole po lewej mały numer wersji (podpis autora jest ukryty w podpowiedzi po najechaniu myszą).
- **Zamykanie powiadomień**: każde powiadomienie ma krzyżyk (zamyka bez wykonywania akcji), prawy przycisk myszy zamyka wszystkie naraz, a w menu ikony przy zegarze jest „Zamknij wszystkie powiadomienia”. Pozostałe powiadomienia zsuwają się na wolne miejsce.
- **Szybkie wyszukiwanie (Ctrl+K albo „Szukaj…” w menu)**: jedno okienko do wszystkiego — wpisz kilka liter (bez ogonków też działa), a Enter przeniesie do ekranu, narzędzia, działania (np. nowa faktura, zasłoń ekran, zamknięcie dnia) albo do historii pacjenta. Asystentka widzi tylko to, do czego ma dostęp.
- **Powitanie**: raz dziennie, przy pierwszym uruchomieniu, krótkie podsumowanie dnia: zadania na dziś, przypomnienia, święto i godziny pracy.
- **Polskie święta** w kalkulatorze dat: dni robocze liczone bez świąt ustawowych (także ruchomych, np. Boże Ciało, i Wigilii od 2025 r.), a data wypadająca w święto jest podpisana jego nazwą.
- **Narzędzia jako kafelki**: każde narzędzie otwiera się na osobnym ekranie (powrót strzałką albo Esc).
- **Notatki GTD**: Skrzynka, Dziś, Następne działania, Czekam na, Kiedyś/może, Zrobione i swobodny Notatnik. Szybkie dodawanie w jednej linii: „Zadzwonić do laboratorium @telefon jutro !” ustawia kontekst, termin (dziś, jutro, dzień tygodnia, 15.10) i ważność. Filtr kontekstów, przenoszenie między listami, przypomnienie z zadania; zaszyfrowane razem z danymi.
- **Więcej narzędzi**: przypomnienia z godziną (np. „14:30” albo „+15” = za 15 minut; powiadomienie i dźwięk), liczenie kasy według nominałów z porównaniem do dzisiejszej gotówki z dokumentów, kalkulator dat (np. kontrola za 6 miesięcy, dni robocze do terminu), rabat i raty, generator haseł (schowek czyści się po ustawionym czasie, domyślnie 30 s, z odliczaniem; także przy blokadzie i wyłączeniu programu), a PESEL pokazuje datę urodzenia, wiek i płeć
  (tylko działania, bez wykonywania kodu), dane firmy po NIP z oficjalnej białej listy VAT (Ministerstwo Finansów) z przyciskiem
  „Wystaw fakturę dla tej firmy” (także w formularzu faktury), sprawdzanie PESEL/NIP/numeru konta,
  kwota słownie i wspólny, zaszyfrowany notatnik gabinetu.
- **Powiadomienia do ustawienia**: czas wyświetlania, dźwięk, powiadomienie startowe, blokada razem
  z komputerem.
- **Tapeta pulpitu** (Ustawienia → Tapeta pulpitu): trzy warianty w kolorach Fakturnika z nazwą
  gabinetu, rysowane w rozdzielczości ekranu; polecana „Turkus nocą”. Poprzednią tapetę można przywrócić.
- **Odporność na awarie**: dane zapisują się po każdej zmianie (atomowo), a plik jest sprawdzany przy
  każdym otwarciu. Gdy okaże się uszkodzony (np. awaria dysku lub prądu), program sam znajdzie
  najnowszą działającą kopię automatyczną i zaproponuje jej przywrócenie, a uszkodzony plik zostawi
  obok. Nieoczekiwany błąd nie zamyka programu: pojawia się komunikat, a szczegóły trafiają do
  `bledy.log` obok danych.
- **Dziennik logowań** każdej próby podania hasła i ważnych operacji (bez nazwisk i nazw plików),
  zabezpieczony łańcuchem skrótów SHA-256; skrót ostatniego wpisu jest też zapisany w zaszyfrowanej
  bazie, więc wykrywane jest również ucięcie końcówki dziennika.
- **Ochrona programu**: działający Fakturnik.exe jest zablokowany przed zmianą, a przy uruchomieniu
  program porównuje się z sumą SHA-256 opublikowaną przy swoim wydaniu i ostrzega, jeśli plik
  został podmieniony. Pełną gwarancję daje dopiero podpis cyfrowy (certyfikat Code Signing).
- **RODO**: szyfrowanie danych, minimalizacja (PESEL domyślnie nie jest drukowany na rachunku,
  podgląd PESEL maskowany), dane osobowe widoczne tylko po wyszukaniu, dziennik bez nazwisk.
  W Ustawieniach → RODO ustawiasz okres przechowywania (domyślnie 5 lat po roku wystawienia)
  i jednym przyciskiem (z hasłem) usuwasz dane osobowe ze starszych dokumentów: numery i kwoty
  zostają. W oknie Pacjenci „Dane osoby” tworzy PDF z informacją o przetwarzaniu i listą dokumentów
  pacjenta (prawo dostępu, art. 15). Eksport CSV jest zabezpieczony przed formułami Excela.
- **Ochrona pliku danych**: gdy program działa, plik jest zablokowany przed zapisem
  i usunięciem przez inne programy; po zamknięciu ma atrybut „tylko do odczytu”, a każda
  zmiana zaszyfrowanego pliku z zewnątrz zostanie wykryta. Na Windows nie da się zrobić pliku
  całkowicie nieusuwalnym dla administratora, dlatego program robi też codzienne
  **kopie automatyczne** w trzech miejscach (patrz wyżej).
- **Szyfrowana kopia zapasowa** (`.fkopia`): jeden plik z danymi i wrzuconymi plikami, zaszyfrowany
  podwójnie (AES-256-GCM i ChaCha20-Poly1305, klucz Argon2id) osobnym hasłem kopii (można ją bezpiecznie trzymać na pendrive lub w chmurze).
  Przywracanie przyjmuje `.fkopia`, `.zip` i `.db`; kopie automatyczne plików trafiają do `Dokumenty\Fakturnik\kopie\pliki`.
- **Automatyczne aktualizacje**: program sprawdza nowe wersje przy starcie i co 15 minut i od razu powiadamia o nowej wersji. Domyślnie aktualizacje są w pełni autonomiczne: usługa systemowa (jeden „daemon” uruchamiany przez Harmonogram zadań) pobiera nową wersję w tle, sprawdza jej sumę SHA-256, uruchamia ją w trybie autotestu i instaluje bez klikania instalatora, a program uruchamia się ponownie, gdy schowasz okno. Opcja „Tylko powiadamiaj o aktualizacji” (Ustawienia → Aktualizacje) wyłącza automat — wtedy instalujesz sam przyciskiem „Aktualizuj teraz”. W instalacji
  z uprawnieniami administratora usługa sama pobiera nową wersję, sprawdza SHA-256 (tylko z GitHuba)
  i ją instaluje, a program uruchamia się ponownie, gdy okno jest schowane. W instalacji bez
  uprawnień administratora (lub wersji przenośnej) program tylko informuje o nowej wersji i instaluje
  ją instalatorem po zgodzie administratora.
  **Dane nie giną przy aktualizacji**: leżą osobno od programu (w `%APPDATA%`), przed instalacją
  program robi ich kopię (`przed-aktualizacja-do-…db` w katalogu kopii), a gdy nowa wersja zmienia
  układ danych, przerabia je automatycznie, zostawiając kopię oryginału. Starsza wersja programu
  odmówi otwarcia danych z nowszej, zamiast je uszkodzić.

Dane programu: `%APPDATA%\Fakturnik\Fakturnik\fakturnik.db`, dziennik obok (`dziennik.log`).

## Audyt bezpieczeństwa (wersja 1.0.24)

Poprawione:
- Rola i nazwa konta asystentki są brane z zaszyfrowanych danych, nie z pliku `konta.json`. Edycja tego pliku nie da już roli właściciela.
- Gdy dane były zaszyfrowane, plik bez szyfrowania podłożony w ich miejsce nie zostanie otwarty. Program proponuje przywrócenie ostatniej zaszyfrowanej kopii. Kopia bez szyfrowania nie zastąpi też zaszyfrowanych danych przy odtwarzaniu.
- Usługa kopii (konto SYSTEM) nie idzie za dowiązaniami ani junctionami, kopiuje tylko pliki Fakturnika i ma limit rozmiaru pliku.
- Kopie chronione każdego użytkownika może czytać tylko on sam (oraz SYSTEM i Administratorzy).
- Instalator przejmuje katalog `ProgramData\Fakturnik` na Administratorów, nawet jeśli wcześniej założył go ktoś inny. Starą wersję odinstalowuje bez uprawnień administratora.
- Dziennik nie zapisuje nazw plików, które mogą zawierać nazwiska pacjentów.
- Program ignoruje zmienne środowiskowe wskazujące obce wtyczki Qt.

Znane ograniczenia (do zrobienia w przyszłości):
- Pliki programu nie mają jeszcze podpisu cyfrowego (certyfikat Authenticode). Aktualizacja sprawdza sumę SHA-256 z wydania, ale nie podpis.
- Asystentka zna klucz danych, więc po usunięciu jej konta warto zmienić hasło właściciela. Pełne unieważnienie dostępu wymaga przebudowy szyfrowania kont.
- Odinstalowanie wymaga hasła Fakturnika także z konta administratora i także po usunięciu pliku programu
  (zapasowa kopia w `ProgramData\Fakturnik\program`). Administrator może jednak ręcznie skasować pliki
  z dysku — tego żaden program nie zablokuje. Dane i kopie zostają wtedy nietknięte i zaszyfrowane.

## Uwaga o KSeF

Program drukuje dokumenty papierowe i nie wysyła ich do Krajowego Systemu e-Faktur.
Czy w danej sytuacji wystarczy rachunek, czy potrzebna jest faktura w KSeF, warto
potwierdzić z księgową.

## Wygląd

Czcionka: [Inter](https://rsms.me/inter/) (licencja SIL OFL, dołączona w `fakturnik/zasoby/czcionki`),
najbliższy darmowy odpowiednik systemowej czcionki Apple (SF Pro, której licencja nie pozwala na
użycie poza urządzeniami Apple). Ikony liniowe w stylu [Lucide](https://lucide.dev) (licencja ISC).

## Test na Macu (bez Windowsa)

Zainstaluj Pythona 3.12 z python.org, pobierz kod (Code → Download ZIP) i w Terminalu:

```
cd <rozpakowany katalog>
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

Na Macu działa wszystko oprócz blokady pliku i podmiany .exe przy aktualizacji (to tylko Windows).

## Dla programisty

```
pip install -r requirements.txt pytest
python -m pytest
python main.py
```

Plik `.exe` buduje GitHub Actions (`.github/workflows/build.yml`) przy każdym pushu i publikuje
wydanie `v1.0.<numer budowania>` z plikiem `Fakturnik.exe.sha256`. Zmiana tabel w bazie: dopisz
kolejny wpis w `MIGRACJE` w `fakturnik/baza.py` (nigdy nie zmieniaj istniejących).
