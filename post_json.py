import requests

response = requests.post(
    "https://httpbin.org/post",
    json={"title": "안녕하세요", "tags": ["python", "scraping"]}
)
print(response.json()["json"])
# {'tags': ['python', 'scraping'], 'title': '안녕하세요'}
