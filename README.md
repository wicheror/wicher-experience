# Mikołaj Wicher — portfolio PL / EN

Gotowa strona statyczna. Wymaga jedynie hostingu plików. Nie potrzebuje WordPressa, bazy danych, Node.js ani usług zewnętrznych. Wszystkie zdjęcia, fonty, style i skrypty są lokalne.

Wygląd: pełnoekranowe otwarcie z autentyczną fotografią College of Wizardry, duża typografia Newsreader i Inter oraz regularna siatka realizacji. Wszystkie sześć projektów ma jednakową szerokość i pole zdjęcia w proporcjach 3:2; na telefonie są wyświetlane w jednej kolumnie. Plakat i znaki wodne pozostają widoczne w pełnym kadrze. Opis działalności znajduje się pod otwarciem, a portret w biogramie. Nagłówek przechodzi z jasnej nawigacji na fotografii do czytelnego paska podczas przewijania. Źródła i galerie pozostają lokalne. Adresy stylów i skryptów zawierają identyfikator zawartości do odświeżania pamięci podręcznej po publikacji.

## GitHub Pages

Adres: https://wicheror.github.io/wicher-experience/

GitHub Pages publikuje folder `docs` z gałęzi publikacyjnej. Foldery `content`, `scripts` i `src` zawierają edytowalne źródła. Aktualizacja opublikowanych plików:

```sh
python3 scripts/build.py --site-url https://wicheror.github.io/wicher-experience
python3 scripts/check.py
python3 -c "import shutil; shutil.copytree('dist', 'docs', dirs_exist_ok=True)"
```

Następnie zapisz zmiany w Git i wyślij je do repozytorium. Materiały fotograficzne i plakaty zachowują prawa swoich autorów; repozytorium nie udziela licencji na ich dalsze wykorzystanie.

## Oglądanie strony

Otwórz `dist/index.html` w przeglądarce. Wersja angielska jest dostępna przez EN i pod `dist/en/index.html`. Nawigacja i podstrony działają również z dysku.

Opcjonalny lokalny serwer, uruchomiony w tym folderze:

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory dist
```

Adres: http://127.0.0.1:8765/ . Zatrzymanie: Ctrl+C.

## Wgranie na serwer

1. Rozpakuj `wicher-experience-do-wgrania.zip` do katalogu publicznego domeny (np. `public_html`). Plik `index.html`, folder `en`, folder `projekty` i folder `assets` powinny leżeć obok siebie.
2. Włącz HTTPS dla swojej domeny w panelu hostingu lub konfiguracji serwera.
3. Gdy znamy domenę, wygeneruj pliki ponownie, żeby dodać adresy kanoniczne, metadane do udostępniania, wersje językowe dla wyszukiwarek i mapę strony:

```sh
python3 scripts/build.py --site-url https://twoja-domena.pl
python3 scripts/check.py
python3 scripts/package.py
```

Zastąp przykładową domenę właściwą. Można także podać pełny adres z podkatalogiem. Bez domeny strona działa w całości; metadane zależne od adresu są pomijane.

Na własnym serwerze Caddy lub Nginx wystarczy udostępnianie plików statycznych z katalogu `dist`. Współdzielony hosting Apache również obsłuży te pliki bez dodatkowych modułów. Serwer powinien rozpoznawać `index.html` jako plik indeksowy.

## Edycja

- `content/site.json`: sześć głównych projektów, opisy PL/EN, role i współpraca.
- `scripts/build.py`, słownik `COPY`: teksty strony głównej, publikacje, oferta, nagrody i kontakt.
- `src/site.css`: wygląd i układy mobilne.
- `src/site.js`: filtry projektów, menu i kopiowanie e-maila.
- `src/assets/images`: zdjęcia w WebP.
- `src/assets/fonts`: lokalne fonty WOFF2 i ich licencje SIL Open Font License.
- `SOURCES.md`: lokalne notatki o źródłach, pomijane w repozytorium i publikowanej stronie.

Po zmianach uruchom `python3 scripts/build.py`, `python3 scripts/check.py` i `python3 scripts/package.py`. Wgrywamy wyłącznie zawartość `dist`, a nie dokumenty robocze i skrypty.

## Zawartość

Dwie wersje strony głównej, po sześć przetłumaczonych opisów projektów oraz dwie strony o materiałach i prywatności — łącznie 16 stron HTML. Filtry działają lokalnie, bez sieci. Podstrony, kontakt i teksty są dostępne bez JavaScriptu.

Zastosowano semantyczny HTML, teksty alternatywne, widoczny fokus, pomijanie nawigacji, respektowanie ograniczenia animacji. Brak formularzy, cookies i analityki. E-mail otwiera program pocztowy; kopiowanie adresu jest dodatkową opcją w obsługiwanych przeglądarkach.

Zdjęcia są podpisane na podstronach i w informacjach o materiałach. Fotografie D8: Kaja Skorzyńska / Larpografia, LarpVenture; zachowano oryginalne znaki wodne. Materiały fotograficzne nie są objęte licencją fontów.
