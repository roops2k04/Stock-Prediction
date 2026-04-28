from services.llm import ask_llm
import json

def parse_intent(query: str):
    prompt = f"""
Classify the query.

Rules:
- If time is mentioned (days, weeks, months, last, trend, chart) → intent = "history"
- If multiple stocks mentioned or "compare" word → intent = "comparison"
- If "news" mentioned → intent = "news"
- Extract correct stock ticker (Tesla → TSLA)
- For comparison, extract ALL symbols as array

Return ONLY JSON:
{{
  "intent": "price | history | fundamentals | comparison | news",
  "symbol": "VALID_TICKER",
  "symbols": ["SYMBOL1", "SYMBOL2"],  // for comparison
  "period": "e.g. 5d, 1mo"
}}

Query: {query}
"""

    response = ask_llm(prompt)

    try:
        return json.loads(response)
    except:
        return {"intent": "price", "symbol": query}