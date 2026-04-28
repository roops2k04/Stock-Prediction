from agent.intent_parser import parse_intent
from agent.router import route

def run_agent(query: str):
    intent_data = parse_intent(query)
    result = route(intent_data)

    return intent_data, result