import yfinance as yf
import matplotlib.pyplot as plt

delnice = ["AAPL", "NVDA", "MSFT"]

podatki = yf.download(delnice, period="6mo")
cene = podatki["Close"]
donosi = cene.pct_change()

vrednost = 1000 * (1 + donosi).cumprod()

print(donosi.std())
print(vrednost.resample("ME").last())
vrh = vrednost.cummax()
padec = vrednost / vrh - 1
print(padec.min())
print(donosi.min())
print(donosi.idxmin())

vrednost.plot(title="Vrednost naložbe 1000 €")
plt.show()