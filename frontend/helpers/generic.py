import datetime
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By


def find_element_extended(locator, driver_instance, suppress_timeout_exception=False, timeout=10, parent_element=None):
    """finds element either on website or within parent
    additional try/except statement protects from stale element exception
    :param locator: XPath (starts with '/') or CSS selector string
    :param parent_element:
    :param driver_instance:
    :param timeout:
    :param suppress_timeout_exception: if true, timeout exception won't be raised; empty list returned instead
    :return:
    """
    by = By.XPATH if locator.startswith('/') else By.CSS_SELECTOR
    found_element = []
    start_time = datetime.datetime.now()
    while len(found_element) == 0:
        elapsed_seconds = (datetime.datetime.now() - start_time).total_seconds()
        if elapsed_seconds > timeout:
            if suppress_timeout_exception:
                return found_element
            else:
                raise WebDriverException(
                    "Timeout : could not find any element with given locator in specified time. locator: " + locator)
        try:
            if parent_element is not None:
                found_element = parent_element.find_elements(by, locator)
            else:
                found_element = driver_instance.find_elements(by, locator)
        except Exception:
            continue
    return found_element
