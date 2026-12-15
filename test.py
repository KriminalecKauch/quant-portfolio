import yfinance as yf

data = yf.download("NVDA", period="1mo")
print("Cene NVDA v zadnjih 5 dneh:")
print(data.tail())