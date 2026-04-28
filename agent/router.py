from tools.stock_price import get_stock_price
from tools.historical import get_historical_data
from tools.fundamentals import get_fundamentals
from tools.comparison import compare_stocks
from tools.news import get_stock_news


def route(intent_data):
    intent = intent_data.get("intent")
    symbol = intent_data.get("symbol")
    symbols = intent_data.get("symbols", [])
    period = intent_data.get("period", "5d")

    if intent == "price":
        return get_stock_price(symbol)

    elif intent == "history":
        return get_historical_data(symbol, period)   

    elif intent == "fundamentals":
        return get_fundamentals(symbol)
    
    elif intent == "comparison":
        if not symbols or len(symbols) < 2:
            return {"error": "Please provide at least 2 stocks to compare"}
        return compare_stocks(symbols)
    
    elif intent == "news":
        return get_stock_news(symbol)

    return {"error": "Unknown intent"}