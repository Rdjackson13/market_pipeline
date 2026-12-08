import yfinance as yf

df  = yf.download('NVDA', period='ytd')

print(df.head())
print(df.shape)

df.to_csv('data/raw/NVDA.csv')