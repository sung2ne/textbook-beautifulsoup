from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://quotes.toscrape.com")

# 명시적 대기
wait = WebDriverWait(driver, 10)
quotes = wait.until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.quote"))
)

for q in quotes:
    text = q.find_element(By.CSS_SELECTOR, "span.text").text
    author = q.find_element(By.CSS_SELECTOR, "small.author").text
    print(f"{author}: {text[:50]}")

driver.quit()
