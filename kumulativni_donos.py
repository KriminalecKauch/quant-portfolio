import yfinance as yf
import matplotlib.pyplot as plt

podatki = yf.download("AAPL", period="6mo")
cene = podatki["Close"]
donosi = cene.pct_change()

rast = (1 + donosi).cumprod()
vrednost = 1000 * rast

print("Vrednost naložbe 1000 € v zadnjih 5 dneh (v €):")
print(vrednost.tail())

vrednost.plot(title="Vrednost naložbe 1000 € v AAPL")
plt.show()