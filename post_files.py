import requests

with open("hello.txt", "w") as f:
    f.write("안녕, 업로드!")

with open("hello.txt", "rb") as f:
    response = requests.post(
        "https://httpbin.org/post",
        files={"upload": f}
    )

print(response.json()["files"])
