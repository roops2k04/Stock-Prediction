import yfinance as yf

def get_ticker(symbol: str):
    return yf.Ticker(symbol)

def get_stock_info(symbol: str):
    return get_ticker(symbol).info

def get_history(symbol: str, period="5d"):
    return get_ticker(symbol).history(period=period)