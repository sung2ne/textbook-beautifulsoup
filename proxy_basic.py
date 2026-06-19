import requests

proxy_url = "http://user:pass@proxy.example.com:8080"

proxies = {
    "http": proxy_url,
    "https": proxy_url,
}

response = requests.get(
    "https://httpbin.org/ip",
    proxies=proxies,
    timeout=10,
)
print(response.json())  # {'origin': '프록시 IP'}
