from services.yahoo import get_ticker
from utils.symbol_mapper import format_symbol


def _extract_news_fields(article: dict):
    """Normalize yfinance news payloads (flat and nested content formats)."""
    content = article.get("content") if isinstance(article.get("content"), dict) else article
    provider = content.get("provider") if isinstance(content.get("provider"), dict) else {}
    click_url = content.get("clickThroughUrl") if isinstance(content.get("clickThroughUrl"), dict) else {}
    canonical_url = content.get("canonicalUrl") if isinstance(content.get("canonicalUrl"), dict) else {}

    title = content.get("title") or article.get("title") or "N/A"
    summary = content.get("summary") or content.get("description") or article.get("summary") or "No summary"
    source = provider.get("displayName") or article.get("source") or "N/A"
    link = click_url.get("url") or canonical_url.get("url") or article.get("link") or "N/A"

    return {
        "Title": str(title)[:120],
        "Summary": str(summary)[:240],
        "Source": source,
        "Link": link,
    }


def get_stock_news(symbol: str, num_news: int = 5):
    """
    Fetch news for a stock symbol
    Returns: list of news articles with title, summary, published date
    """
    symbol = format_symbol(symbol)
    
    try:
        ticker = get_ticker(symbol)
        
        # Get news from yfinance
        if hasattr(ticker, 'news') and ticker.news:
            news_list = ticker.news[:num_news]
            
            formatted_news = []
            for idx, article in enumerate(news_list, 1):
                normalized = _extract_news_fields(article)
                formatted_news.append({
                    "No": idx,
                    "Title": normalized["Title"],
                    "Summary": normalized["Summary"],
                    "Source": normalized["Source"],
                    "Link": normalized["Link"],
                })
            
            if formatted_news:
                return {
                    "symbol": symbol,
                    "news_count": len(formatted_news),
                    "news": formatted_news
                }
            else:
                return {"symbol": symbol, "message": "No news available"}
        else:
            return {"symbol": symbol, "message": "No news available for this ticker"}
            
    except Exception as e:
        return {
            "symbol": symbol,
            "error": f"Failed to fetch news: {str(e)}"
        }
