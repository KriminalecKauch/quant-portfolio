# Učni načrt: kvantitativno trgovanje

**Čas:** 3–4 ure na teden (npr. dve lekciji po 60–90 minut in kratka ponovitev)
**Sektorja:** tehnologija in obramba
**Cilj:** repozitorij s projekti za CV, ki jih znam na razgovoru sam razložiti
**Trenutno:** faza 0

Trajanja so ocene. Skupaj je to okoli 43 tednov dela, z izpiti in počitnicami
torej približno do konca leta 2027. Bolje je zamuditi kot preskočiti razumevanje.

| Faza | Tema | Tedni |
|---|---|---|
| 0 | Utrditev in ureditev kode | 2 |
| 1 | Papirni portfelj: 5 delnic na 2 tedna | 5 |
| 2 | Regresija | 5 |
| 3 | Multipla regresija in predpostavke | 5 |
| 4 | Walk-forward backtest | 5 |
| 5 | 100 delnic in Bayesova inferenca | 10 |
| 6 | Algoritem sam išče vzorce | 6 |
| 7 | Agentni workflow | 5 |

Portfelj je pred regresijo, ker zanj že znam dovolj in ker mora teči dlje časa,
da rezultat kaj pomeni. Regresija pride na vrsto okoli drugega semestra, ko
imam predvidoma statistiko tudi na faksu.

---

## Že narejeno
- [x] VS Code, Git, virtualno okolje, knjižnice
- [x] Prenos cen, dnevni donosi, volatilnost, grafi
- [x] Primerjava več delnic in največji padec od vrha
- [x] Prve funkcije
- [x] Strategija z drsečim povprečjem, signal zamaknjen za en dan
- [x] Backtest na 5 delnicah s stroški in Sharpovim razmerjem

## Faza 0: Utrditev in ureditev kode
**Zakaj:** na tej kodi stoji vse naprej.

- [x] Brez pomoči razložim vsako vrstico v `backtest.py`. Posebej: kaj naredi
      `.shift(1)` in kaj bi bilo narobe brez njega?
- [ ] Ponovim spremenljivke, sezname, slovarje, zanke, `if` in funkcije.
      Iz glave napišem izračun donosov z zanko, brez pandas.
- [ ] `funkcije.py` ob uvozu trenutno sam prenese podatke in izpisuje. Spoznam
      `if __name__ == "__main__":` in to popravim tukaj in v `backtest.py`.
- [ ] `backtest()` rezultate vrača (`return`) in jih ne samo izpiše. Iz njih
      naredim eno tabelo za vse delnice.
- [ ] Popravim oznako valute: cene ameriških delnic so v dolarjih, ne v evrih.
- [ ] V README dopišem omejitev: test je na 5 današnjih zmagovalcih.

**Preverjanje:** zakaj je rezultat na AAPL, MSFT, NVDA, GOOGL in AMZN verjetno
lepši, kot bi ga dosegel nekdo, ki bi delnice izbiral pred 5 leti?

## Faza 1: Papirni portfelj
**Projekt za CV:** portfelj z zapisanimi pravili in primerjavo z indeksom

- [ ] Izberem indeks, ki ga skušam premagati. Izhodišče: pol XLK (tehnologija),
      pol ITA (obramba), za širšo sliko še SPY. Razložim svojo izbiro.
- [ ] Določim seznam 20–30 delnic iz obeh sektorjev in ga ne spreminjam sproti.
- [ ] Spoznam 3 pristope: momentum, nizka volatilnost, vrednotenje.
      Za vsakega zapišem, zakaj bi deloval in kdaj odpove. Izberem enega.
- [ ] Pravila zapišem v `STRATEGIJA.md`, še preden vidim rezultat:
      - kako vsaka 2 tedna izberem 5 delnic
      - koliko denarja gre v vsako (enako ali po volatilnosti)
      - kdaj prodam in največ koliko je lahko v enem sektorju
      - stroški na posel
- [ ] Skripta na izbrani datum izpiše 5 delnic po pravilih.
- [ ] Skripta za balansiranje: trenutne uteži → ciljne uteži → kaj kupiti/prodati.
- [ ] Papirni portfelj zaženem. Vsak posel gre v CSV z datumom in razlogom.
- [ ] Graf: portfelj proti indeksu.

**Od tu naprej vsaka 2 tedna (15 minut):** izbor, balansiranje, zapis, commit.
**Preverjanje:** ali sem indeks premagal z izbiro delnic ali samo z več tveganja?

## Faza 2: Regresija
**Projekt za CV:** koliko gibanja Nvidie pojasni trg
**Knjižnica:** `statsmodels`

- [ ] Osnove: povprečje, varianca, korelacija, normalna porazdelitev.
- [ ] Kaj je regresijska premica in kaj ostanek. Najprej na 5 točkah na papirju.
- [ ] Donos NVDA glede na donos SPY: alfa, beta, R².
- [ ] Standardna napaka, p-vrednost, interval zaupanja.
- [ ] Beta po obdobjih: ali je stalna?
- [ ] Isto za eno obrambno delnico in primerjava.

**Preverjanje:** zakaj delam regresijo na donosih in ne na cenah?

## Faza 3: Multipla regresija in predpostavke
**Projekt za CV:** kaj poganja donose tehnologije in obrambe

- [ ] Dodam dejavnike: trg, sektor, obrestne mere, nafta.
- [ ] Koeficient "ob ostalem nespremenjenem", popravljeni R².
- [ ] Predpostavke, vsaka s testom ali grafom in razlago, kaj storim ob kršitvi:
      - [ ] linearnost
      - [ ] neodvisnost ostankov (avtokorelacija)
      - [ ] homoskedastičnost (enaka razpršenost ostankov)
      - [ ] normalnost ostankov
      - [ ] multikolinearnost (VIF)
- [ ] Robustne standardne napake.
- [ ] Kratko poročilo z ugotovitvami in omejitvami.

**Preverjanje:** katera predpostavka je pri donosih delnic skoraj vedno kršena?

## Faza 4: Walk-forward backtest
**Projekt za CV:** pošten test strategije iz faze 1

- [ ] Razlika med učnim in testnim obdobjem.
- [ ] Namerno preveč prilagodim strategijo: preizkusim 50 dolžin drsečega
      povprečja, vzamem najboljšo in pogledam, kako dela na novih podatkih.
- [ ] Napišem walk-forward zanko: izberi na preteklosti, testiraj na naslednjem
      obdobju, pomakni okno, ponovi.
- [ ] Strategijo iz faze 1 testiram s stroški in proti indeksu.
- [ ] Donos, volatilnost, Sharpe in največji padec v eni tabeli.
- [ ] Zapišem ugotovitev, tudi če strategija ne deluje.

**Preverjanje:** zakaj navadna naključna delitev podatkov tukaj ni dovoljena?

## Faza 5: 100 delnic in Bayesova inferenca
**Projekt za CV:** model ocene vrednosti z negotovostjo in signalom
**Knjižnica:** `PyMC`

- [ ] Bayesovo pravilo na preprostem primeru, nato met kovanca v kodi.
- [ ] Apriorna in aposteriorna porazdelitev, verodostojni interval.
- [ ] Regresijo iz faze 2 ponovim po Bayesovo in primerjam.
- [ ] Zberem podatke za okoli 100 delnic iz obeh sektorjev.
      Najprej preverim, ali je zgodovina poslovnih podatkov dovolj dolga in
      kdaj so bili podatki objavljeni. Brezplačni viri so tu omejeni.
- [ ] Kaj pojasni vrednotenje: rast, marža, dolg, velikost, sektor.
- [ ] Hierarhični model: sektorja si delita informacije, a nista enaka.
- [ ] Primer NVDA: kakšen razpon vrednosti da model in kje je dejanska cena?
- [ ] Pravilo kupi / prodaj / nič. Signal samo, ko je odstopanje večje od
      negotovosti modela.
- [ ] Signal preverim z walk-forward iz faze 4.

**Pozor:** model ne pove "prave" cene. Pove, koliko pojasnijo izbrani dejavniki.
Odstopanje pogosto pomeni, da modelu nekaj manjka, ne da je delnica poceni.
**Preverjanje:** kako bi ločil napačno ceno od pomanjkljivega modela?

## Faza 6: Algoritem sam išče vzorce
**Projekt za CV:** strojno učenje proti preprostemu pravilu
**Knjižnica:** `scikit-learn`

- [ ] Kaj napovedujem in iz katerih značilk (samo iz podatkov, znanih tisti dan).
- [ ] Najprej logistična regresija, nato odločitveno drevo in naključni gozd.
- [ ] Kontrola: isti postopek na naključno premešanih podatkih. Če tudi tam
      najde "vzorec", mu ne zaupam.
- [ ] Walk-forward s stroški, primerjava z indeksom in strategijo iz faze 1.
- [ ] Zapišem, koliko različic sem preizkusil.

**Preverjanje:** če preizkusim 100 naključnih strategij, koliko jih bo
videti dobrih samo po sreči?

## Faza 7: Agentni workflow
**Projekt za CV:** celoten sistem od podatkov do poročila

- [ ] Ločeni koraki: podatki → model → signal → portfelj → poročilo.
- [ ] En ukaz zažene vse. Dodam preverjanje napak in zapisovanje dogajanja.
- [ ] Kaj je agent in kdaj je navadna skripta boljša izbira.
- [ ] Agent naredi poročilo in opozori na nenavadne podatke. Izračune dela koda.
- [ ] Samodejni zagon vsaka 2 tedna. Predloge potrdim sam.
- [ ] Končni README za celoten repozitorij.

---

## Dnevnik
| Datum | Kaj sem naredil | Česa še ne razumem |
|---|---|---|
| 2026-12-29 | Razložil vse bloke v `backtest.py`: parametri, `dropna`, signal, `shift(1)` in pogled v prihodnost, posli in stroški, `cumprod`, Sharpe, zanka | Decimalno v odstotke (0.001 = 0,1 %); `√252` preračuna na leto; cena nad povprečjem pomeni imeti delnico; primerja se z današnjim povprečjem |
