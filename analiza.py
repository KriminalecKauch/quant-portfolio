import yfinance as yf
import matplotlib.pyplot as plt

podatki = yf.download("AAPL", period="6mo")

cene = podatki["Close"]
donosi = cene.pct_change()

print(donosi.tail())
print(donosi.mean())
print(donosi.std())
donosi.plot(title="Dnevni donosi AAPL")
plt.show()