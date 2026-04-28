from services.yahoo import get_stock_info
from utils.symbol_mapper import format_symbol

def get_stock_price(symbol: str):
    symbol = format_symbol(symbol)
    info = get_stock_info(symbol)

    return {
        "symbol": symbol,
        "current_price": info.get("currentPrice"),
        "previous_close": info.get("previousClose"),
        "currency": info.get("currency")
    }