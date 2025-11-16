from selenium import webdriver
from selenium.webdriver.edge.options import Options
import pytest
import time


def testBrowser():
    driver = None
    try:
        opts = Options()
        # Selenium 4.6+ auto-manages the driver
        driver = webdriver.Edge(options=opts)
        driver.get('https://www.saucedemo.com/')
        driver.maximize_window()
        time.sleep(2)
    finally:
        if driver:
            driver.quit()
