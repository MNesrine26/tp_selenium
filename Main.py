from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

print("Lancement Chrome...")

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
service=Service(ChromeDriverManager().install()),
options=options
)

print("Chrome ouvert")

driver.get("https://ecommerce-playground.lambdatest.io/index.php")

print("Site ouvert")

time.sleep(10)

driver.quit()