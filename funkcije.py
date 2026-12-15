import yfinance as yf


def donos_v_odstotkih(zacetek, konec):
    donos = konec / zacetek - 1
    return round(donos * 100, 2)


def prenesi_donose(delnice, obdobje):
    podatki = yf.download(delnice, period=obdobje)
    cene = podatki["Close"]
    return cene.pct_change()


def letna_volatilnost(donosi):
    return donosi.std() * 252 ** 0.5


print("Sprememba s 1000 € na 621 €:", donos_v_odstotkih(1000, 621), "%")
print("Rast z 900 € na 1000 €:", donos_v_odstotkih(900, 1000), "%")
print("Rast s 500 € na 1000 €:", donos_v_odstotkih(500, 1000), "%")
print()

donosi = prenesi_donose(["AAPL", "NVDA"], "6mo")
print("Volatilnost AAPL in NVDA (6 mesecev):")
print(donosi.std())
print()

donosi_msft = prenesi_donose("MSFT", "1y")
print("Volatilnost MSFT (1 leto):")
print(donosi_msft.std())
print()

print("Letna volatilnost AAPL in NVDA (6 mesecev):")
print(letna_volatilnost(donosi))