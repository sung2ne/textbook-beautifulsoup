from bs4 import BeautifulSoup

html = """
<img src="placeholder.png" data-src="real-image.jpg" alt="실제 이미지">
<img src="logo.png" srcset="logo@2x.png 2x, logo@3x.png 3x">
"""

soup = BeautifulSoup(html, "lxml")

for img in soup.find_all("img"):
    src = img.get("data-src") or img.get("src")
    alt = img.get("alt", "")
    print(f"{src} ({alt})")
