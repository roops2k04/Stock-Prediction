from utils.symbol_mapper import format_symbol
from utils.period_mapper import format_period
from services.yahoo import get_history

def get_historical_data(symbol: str, period="5d"):
    symbol = format_symbol(symbol)
    period = format_period(period)

    df = get_history(symbol, period)

    if df is None or df.empty:
        return {"error": f"No data found for {symbol}"}

    return df[["Open", "High", "Low", "Close"]]