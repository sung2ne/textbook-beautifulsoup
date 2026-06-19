import requests

# Network 탭에서 발견한 API
response = requests.get(
    "https://target-site.com/api/products",
    params={"page": 1, "size": 20},
    headers={"User-Agent": "Mozilla/5.0 ..."}
)
products = response.json()["items"]
print(f"{len(products)}개 상품")
