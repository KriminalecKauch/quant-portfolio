import yfinance as yf
import matplotlib.pyplot as plt

podatki = yf.download("AAPL", period="1y")
cene = podatki["Close"]["AAPL"].dropna()

povprecje_20 = cene.rolling(20).mean()

print("20-dnevno drseče povprečje v zadnjih 5 dneh:")
print(povprecje_20.tail())

plt.plot(cene, label="Cena")
plt.plot(povprecje_20, label="20-dnevno povprečje")
plt.legend()
plt.title("AAPL: cena in drseče povprečje")
plt.show()