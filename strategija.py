import yfinance as yf
import matplotlib.pyplot as plt

delnica = "MSFT"
dni = 50

podatki = yf.download(delnica, period="1y")
cene = podatki["Close"][delnica].dropna()
donosi = cene.pct_change()

povprecje = cene.rolling(dni).mean()

signal = cene > povprecje
pozicija = signal.shift(1, fill_value=False)

donosi_strategije = donosi * pozicija

vrednost_kupi_drzi = 1000 * (1 + donosi).cumprod()
vrednost_strategije = 1000 * (1 + donosi_strategije).cumprod()

padec_kupi_drzi = vrednost_kupi_drzi / vrednost_kupi_drzi.cummax() - 1
padec_strategije = vrednost_strategije / vrednost_strategije.cummax() - 1

print("Kupi in drži, končna vrednost (v €):")
print(round(vrednost_kupi_drzi.iloc[-1], 2))
print()
print("Strategija z drsečim povprečjem, končna vrednost (v €):")
print(round(vrednost_strategije.iloc[-1], 2))
print()
print("Delež dni v naložbi:")
print(round(pozicija.mean(), 2))
print()
print("Največji padec od vrha, kupi in drži:")
print(round(padec_kupi_drzi.min(), 3))
print()
print("Največji padec od vrha, strategija:")
print(round(padec_strategije.min(), 3))

plt.plot(vrednost_kupi_drzi, label="Kupi in drži")
plt.plot(vrednost_strategije, label="Strategija")
plt.legend()
plt.title(delnica + ": strategija z drsečim povprečjem")
plt.show()