from services.yahoo import get_stock_info
from utils.symbol_mapper import format_symbol

def get_fundamentals(symbol: str):
    symbol = format_symbol(symbol)
    info = get_stock_info(symbol)

    return {
        "symbol": symbol,
        "PE": info.get("trailingPE"),
        "market_cap": info.get("marketCap"),
        "EPS": info.get("trailingEps")
    }