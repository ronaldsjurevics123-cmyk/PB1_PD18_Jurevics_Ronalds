# CI refleksija

## 1. Kas notika kad tests bija kludains?

Testa `test_pozitivi_skaitli` sagaidamo vertibu nomainiju no 5 uz 6 un nosutiju izmainu uz GitHub. Actions izpilde kluva sarkana un izvade bija `AssertionError: 5 != 6`. Funkcija bija pareiza un kluda bija pasa testa. Parejie divi testi bija sekmigi bet visa parbaude tomer skaitijas neveiksmiga.

## 2. Kapec CI palidz atri pamanit kludas?

Parbaude sakas pati pec katra `git push` un nav jaatceras palaist testus ar roku. Mana darba sarkanais statuss bija pie konkreta commit. Tapec uzreiz bija skaidrs kura izmaina kludu radija. Izvade bija redzams ari testa nosaukums un rinda un abas vertibas.

## 3. Ka Definition of Done palidz komandai?

Visiem ir viens un tas pats saraksts kad darbs ir pabeigts. Bez ta viens var domat ka pietiek uzrakstit funkciju bet cits gaida ari testus un README. Saja projekta pec koda uzrakstisanas darbs vel nebija gatavs jo vajadzeja zalu CI un aizvertus Issues.

## 4. Ka mainijas mana attieksme pret git push?

Agrak `git push` man bija tikai failu nosutisana uz GitHub. Tagad tas ir ari parbaudes sakums un pec ta jaapskatas Actions statuss. Eksperimenta redzeju ka kludains commit paliek vesture ar sarkanu atzimi. Tapec pirms `git push` ir verts testus palaist lokali.
