# Musikkbibliotek

Skoleoppgave i Python om klasser og objekter: en spilleliste med sanger som leses fra fil. «Spill av» betyr her at sangen skrives ut i terminalen.

## Filer

| Fil | Innhold |
|---|---|
| `sang.py` | Klassen `Sang`: spill av, og sjekk artist, tittel eller begge |
| `spilleliste.py` | Klassen `Spilleliste`: les fra fil, legg til, fjern, spill av, finn sang og hent alle sanger av en artist |
| `musikk.txt` | Sanger på formen `tittel;artist`, én per linje |
| `sangtester.py` | Testprogram for `Sang` |
| `spillelistetester.py` | Testprogram for `Spilleliste` |

## Kjøre programmene

Krever Python 3 og ingen andre pakker. Kjør fra repoets mappe, siden `musikk.txt` leses med relativ sti:

```bash
python3 sangtester.py
python3 spillelistetester.py
```

## Merk

`sjekkArtist` gir treff hvis ett av ordene i navnet stemmer, slik at «Lord Gaga» gir treff på Lady Gaga. Det er slik oppgaven og testene vil ha det, men betyr også at vanlige ord som «The» gir treff på mange artister.
