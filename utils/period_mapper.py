def format_period(text: str) -> str:
    text = text.lower()

    if "day" in text:
        num = "".join([c for c in text if c.isdigit()])
        return f"{num or 5}d"

    if "month" in text:
        num = "".join([c for c in text if c.isdigit()])
        return f"{num or 1}mo"

    if "year" in text:
        num = "".join([c for c in text if c.isdigit()])
        return f"{num or 1}y"

    return "5d"