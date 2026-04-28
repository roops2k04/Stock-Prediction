import yfinance as yf


def is_valid_ticker(symbol: str) -> bool:
    try:
        data = yf.Ticker(symbol).history(period="1d")
        return not data.empty
    except:
        return False


def format_symbol(symbol: str) -> str:
    symbol = symbol.upper().strip()

    if is_valid_ticker(symbol):
        return symbol

    guess = symbol.replace(" ", "")[:5]
    if is_valid_ticker(guess):
        return guess

    if is_valid_ticker(f"{symbol}.NS"):
        return f"{symbol}.NS"

    if is_valid_ticker(f"{symbol}.BO"):
        return f"{symbol}.BO"

   
    return symbol