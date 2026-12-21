# PB1_PD18 - CI pamati

Neliels Python projekts ar saskaitisanas funkciju. Pec katra `git push` GitHub Actions automatiski palaiz testus.

## Faili

- `kalkulators.py` - funkcija `saskaitit(a, b)`
- `test_kalkulators.py` - automatiskie testi
- `.github/workflows/main.yml` - CI konfiguracija
- `ci_refleksija.md` - atbildes uz jautajumiem par CI

## Testu palaisana

Projekta sakne izpildi:

```text
python -m unittest discover
```

## Definition of Done

Darbs ir pabeigts tikai tad ja izpilditi visi cetri nosacijumi:

- Funkcija `saskaitit` atgriez pareizu summu.
- Lokali izpildits vismaz viens tests un visi testi ir sekmigi.
- Pedeja GitHub Actions parbaude ir zala.
- Visi cetri obligatie Issues ir aizverti.
