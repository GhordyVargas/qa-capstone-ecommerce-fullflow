import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def wait_for_element(driver, locator, timeout=10):
    """Wait for element to be present"""
    wait = WebDriverWait(driver, timeout)
    return wait.until(EC.presence_of_element_located(locator))

def wait_for_clickable(driver, locator, timeout=10):
    """Wait for element to be clickable"""
    wait = WebDriverWait(driver, timeout)
    return wait.until(EC.element_to_be_clickable(locator))

def scroll_to_element(driver, element):
    """Scroll page to bring element into view"""
    driver.execute_script("arguments[0].scrollIntoView(true);", element)
    time.sleep(0.5)

def take_screenshot(driver, filename):
    """Take screenshot and save with given filename"""
    driver.save_screenshot(f"screenshots/{filename}")
    print(f"Screenshot saved: {filename}")

def highlight_element(driver, element):
    """Highlight element for debugging"""
    driver.execute_script("arguments[0].style.border = '3px solid red'", element)
