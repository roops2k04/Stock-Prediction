from services.yahoo import get_stock_info, get_history
from utils.symbol_mapper import format_symbol
import pandas as pd


def _get_fallback_previous_close(symbol: str):
    """Use recent historical close as fallback when previousClose is missing."""
    history = get_history(symbol, period="5d")
    if history is None or history.empty or "Close" not in history.columns:
        return None
    closes = history["Close"].dropna()
    if len(closes) >= 2:
        return float(closes.iloc[-2])
    if len(closes) == 1:
        return float(closes.iloc[-1])
    return None

def compare_stocks(symbols: list):
    """
    Compare multiple stocks
    Returns: symbol, current_price, previous_close, % change, market_cap
    """
    if not symbols:
        return {"error": "No symbols provided"}
    
    comparison_data = []
    
    for symbol in symbols:
        symbol = format_symbol(symbol)
        try:
            info = get_stock_info(symbol)
            
            current_price = info.get("currentPrice", 0)
            previous_close = info.get("previousClose", 0)

            # Fallback when previous close is missing from info payload
            if not previous_close:
                previous_close = _get_fallback_previous_close(symbol)
            
            # Calculate % change
            if current_price and previous_close and previous_close != 0:
                pct_change = ((current_price - previous_close) / previous_close) * 100
            else:
                pct_change = 0
            
            comparison_data.append({
                "Symbol": symbol,
                "Current Price": round(current_price, 2) if current_price else "N/A",
                "Previous Close": round(previous_close, 2) if previous_close else "N/A",
                "% Change": round(pct_change, 2),
                "Market Cap": info.get("marketCap", "N/A"),
                "PE Ratio": info.get("trailingPE", "N/A"),
                "Currency": info.get("currency", "")
            })
        except Exception as e:
            comparison_data.append({
                "Symbol": symbol,
                "Error": str(e)
            })
    
    # Return as DataFrame for better display
    return pd.DataFrame(comparison_data)
