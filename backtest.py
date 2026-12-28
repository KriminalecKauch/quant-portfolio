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

    vrednost_prejsnji_dan = vrednost_strategije.shift(1, fill_value=1000)
    placani_stroski = (vrednost_prejsnji_dan * posli * strosek).sum()

    sharpe_kupi_drzi = donosi.mean() / donosi.std() * 252 ** 0.5
    sharpe_strategije = donosi_strategije.mean() / donosi_strategije.std() * 252 ** 0.5

    print(delnica)
    print("  kupi in drži:", round(vrednost_kupi_drzi.iloc[-1]), "€")
    print("  strategija:  ", round(vrednost_strategije.iloc[-1]), "€")
    print("  število poslov:", posli.sum())
    print("  plačani stroški:", round(placani_stroski), "€")
    print("  Sharpe kupi in drži:", round(sharpe_kupi_drzi, 2))
    print("  Sharpe strategija:  ", round(sharpe_strategije, 2))


delnice = ["AAPL", "MSFT", "NVDA", "GOOGL", "AMZN"]

for delnica in delnice:
    backtest(delnica, 20, "5y", 0.001)
