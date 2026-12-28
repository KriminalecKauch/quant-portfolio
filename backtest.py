import yfinance as yf


def backtest(delnica, dni, obdobje, strosek):
    podatki = yf.download(delnica, period=obdobje, progress=False)
    cene = podatki["Close"][delnica].dropna()
    donosi = cene.pct_change()

    povprecje = cene.rolling(dni).mean()
    pozicija = (cene > povprecje).shift(1, fill_value=False)

    posli = pozicija != pozicija.shift(1, fill_value=False)
    donosi_strategije = donosi * pozicija - posli * strosek

    vrednost_kupi_drzi = 1000 * (1 + donosi).cumprod()
    vrednost_strategije = 1000 * (1 + donosi_strategije).cumprod()

    print(delnica)
    print("  kupi in drži:", round(vrednost_kupi_drzi.iloc[-1]), "€")
    print("  strategija:  ", round(vrednost_strategije.iloc[-1]), "€")
    print("  število poslov:", posli.sum())


delnice = ["AAPL", "MSFT", "NVDA", "GOOGL", "AMZN"]

for delnica in delnice:
    backtest(delnica, 20, "5y", 0.001)
