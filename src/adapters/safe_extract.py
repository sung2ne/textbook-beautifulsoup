from bs4 import Tag


def safe_text(tag: Tag | None, selector: str, default: str = "") -> str:
    """selector로 찾은 요소의 텍스트를 안전하게 반환."""
    if not tag:
        return default
    el = tag.select_one(selector)
    if not el:
        return default
    return el.get_text(strip=True)


def safe_attr(tag: Tag | None, selector: str, attr: str, default: str = "") -> str:
    if not tag:
        return default
    el = tag.select_one(selector)
    if not el:
        return default
    return el.get(attr, default)
