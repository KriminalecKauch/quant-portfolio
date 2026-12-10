import yfinance as yf
import matplotlib.pyplot as plt

podatki = yf.download("NVDA", period="6mo")

cene = podatki["Close"]
donosi = cene.pct_change()

print(donosi.tail())
print(donosi.mean())
donosi.plot(title="Dnevni donosi NVDA")
plt.show()