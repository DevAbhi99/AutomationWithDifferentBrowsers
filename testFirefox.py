from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from webdriver_manager.firefox import GeckoDriverManager
import pytest
import time






def testBrowser():
    try:
        opts=Options()
        service=Service(GeckoDriverManager().install())
        driver=webdriver.Firefox(service=service, options=opts)
        driver.get('https://www.saucedemo.com/')
        driver.maximize_window()
        time.sleep(2)
    finally:
        if driver:
            driver.quit()