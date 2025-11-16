from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pytest
import time


opts=Options()
opts.add_argument("--proxy-server='direct://'")
opts.add_argument("--proxy-bypass-list=*")
opts.add_argument("--disable-quic")
# Accept intercepted/self-signed certs if present
opts.set_capability("acceptInsecureCerts", True)
opts.add_argument("--incognito")
# Docker/Jenkins compatibility options
#opts.add_argument("--headless")
opts.add_argument("--no-sandbox")
opts.add_argument("--disable-dev-shm-usage")
opts.add_argument("--disable-gpu")
opts.add_argument("--window-size=1920,1080")


service=Service(ChromeDriverManager().install())


driver=webdriver.Chrome(service=service, options=opts)

def testBrowser():
    driver.get('https://www.saucedemo.com/')
    driver.maximize_window()
    time.sleep(2)
    driver.quit()