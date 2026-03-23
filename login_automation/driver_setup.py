from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


def create_driver(headless: bool = True) -> webdriver.Chrome:
    """Create and return a Chrome WebDriver instance."""
    chrome_options = Options()
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")

    if headless:
        chrome_options.add_argument("--headless=new")

    service = Service()
    return webdriver.Chrome(service=service, options=chrome_options)
