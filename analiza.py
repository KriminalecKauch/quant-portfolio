import yfinance as yf
import matplotlib.pyplot as plt

podatki = yf.download("AAPL", period="6mo")

cene = podatki["Close"]
donosi = cene.pct_change()

print("Dnevni donosi v zadnjih 5 dneh:")
print(donosi.tail())
print()
print("Povprečni dnevni donos:")
print(donosi.mean())
print()
print("Volatilnost (standardni odklon dnevnih donosov):")
print(donosi.std())

donosi.plot(title="Dnevni donosi AAPL")
plt.show()