def validate_quote(quote_data: dict) -> bool:
    """quote 데이터의 유효성 검사."""
    if not isinstance(quote_data.get("text"), str):
        return False
    if len(quote_data["text"]) < 5:
        return False
    if not isinstance(quote_data.get("author"), str):
        return False
    return True


def safe_extract_quote(quote_div):
    data = {
        "text": quote_div.select_one("span.text").get_text(strip=True) if quote_div.select_one("span.text") else None,
        "author": quote_div.select_one("small.author").get_text(strip=True) if quote_div.select_one("small.author") else None,
    }

    if not validate_quote(data):
        return None
    return data
