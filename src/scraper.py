from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

def setup_selenium():
    options = Options()
    options.add_argument('--headless') 
    options.add_argument('--no-sandbox')
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    return driver

def collect_data(url):
    driver = setup_selenium()
    try:
        driver.get(url)
        time.sleep(5)  
        tweets = driver.find_elements("css selector", 'article')
        data = [t.text for t in tweets if len(t.text) > 5]
        return data
    finally:
        driver.quit()