import yfinance as yf
import matplotlib.pyplot as plt

delnice = ["AAPL", "NVDA", "MSFT"]

podatki = yf.download(delnice, period="6mo")
cene = podatki["Close"]
donosi = cene.pct_change()

vrednost = 1000 * (1 + donosi).cumprod()

print(donosi.std())
print(vrednost.resample("ME").last())

vrednost.plot(title="Vrednost naložbe 1000 €")
plt.show()