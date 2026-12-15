import yfinance as yf
import matplotlib.pyplot as plt

delnice = ["AAPL", "NVDA", "MSFT"]

podatki = yf.download(delnice, period="6mo")
cene = podatki["Close"]
donosi = cene.pct_change()

vrednost = 1000 * (1 + donosi).cumprod()

vrh = vrednost.cummax()
padec = vrednost / vrh - 1

print("Volatilnost (standardni odklon dnevnih donosov):")
print(donosi.std())
print()
print("Vrednost naložbe 1000 € ob koncu vsakega meseca (v €):")
print(vrednost.resample("ME").last())
print()
print("Največji padec od vrha:")
print(padec.min())
print()
print("Najhujši dan (dnevni donos):")
print(donosi.min())
print()
print("Datum najhujšega dne:")
print(donosi.idxmin())

vrednost.plot(title="Vrednost naložbe 1000 €")
plt.show()