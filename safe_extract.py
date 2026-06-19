def extract_link(soup_or_tag) -> dict:
    """첫 a 태그에서 href와 텍스트를 안전하게 추출."""
    a = soup_or_tag.find("a")
    if not a:
        return {"href": None, "text": None}
    return {
        "href": a.get("href", "").strip(),
        "text": a.get_text(strip=True),
    }


def extract_image(soup_or_tag) -> dict:
    """첫 img 태그에서 src와 alt를 안전하게 추출."""
    img = soup_or_tag.find("img")
    if not img:
        return {"src": None, "alt": None}
    return {
        "src": img.get("data-src") or img.get("src", ""),
        "alt": img.get("alt", ""),
    }
