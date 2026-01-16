<<<<<<< HEAD
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

from utilities.utility_tools import logandscreen


class SeleniumBase:
    """
    Base class for all page objects.
    Provides common Selenium interactions with explicit waits, logging & screenshots on failure.
    """

    def __init__(self, driver, timeout=12):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)
        self.actions = ActionChains(driver)

    # ── Core wait & get method ───────────────────────────────────────────────
    def _get(self, locator, condition, timeout=None):
        timeout = timeout or self.timeout
        try:
            return self.wait.until(condition(locator))
        except TimeoutException as e:
            name = str(locator).split('=')[-1].strip("')\"]")[:30]
            logandscreen.error(f"[TIMEOUT] {condition.__name__} failed → {locator}")
            logandscreen.screenshot(self.driver, f"timeout_{name}")
            raise e
        except StaleElementReferenceException:
            logandscreen.warning(f"[STALE] Retrying → {locator}")
            return self.wait.until(condition(locator))  # simple one-time retry
        except Exception as e:
            name = str(locator).split('=')[-1].strip("')\"]")[:30]
            logandscreen.error(f"[FAIL] {type(e).__name__} on {locator}")
            logandscreen.screenshot(self.driver, f"fail_{name}")
            raise

    # ── Basic actions ────────────────────────────────────────────────────────
    def click(self, locator):
        el = self._get(locator, EC.element_to_be_clickable)
        el.click()
        logandscreen.info(f"Clicked → {locator}")

    def send_keys(self, locator, text: str, clear_first=True, slow=False):
        el = self._get(locator, EC.visibility_of_element_located)

        if clear_first:
            el.clear()

        if slow:
            for char in text:
                el.send_keys(char)
                time.sleep(0.05)  # very slow typing if needed
        else:
            el.send_keys(text)

        logandscreen.info(f"Typed '{text[:50]}{'...' if len(text) > 50 else ''}' → {locator}")

    def get_text(self, locator, strip=True):
        el = self._get(locator, EC.visibility_of_element_located)
        txt = el.text
        if strip:
            txt = txt.strip()
        logandscreen.info(f"Read: '{txt[:80]}{'...' if len(txt) > 80 else ''}' from {locator}")
        return txt

    def get_attribute(self, locator, attr_name: str):
        el = self._get(locator, EC.presence_of_element_located)
        value = el.get_attribute(attr_name) or ""
        logandscreen.info(f"Got {attr_name} = '{value[:60]}...' from {locator}")
        return value

    def select_by_text(self, locator, visible_text: str):
        el = self._get(locator, EC.element_to_be_clickable)
        Select(el).select_by_visible_text(visible_text)
        logandscreen.info(f"Selected '{visible_text}' → {locator}")

    def select_radio(self, locator):
        radio = self._get(locator, EC.element_to_be_clickable)
        if not radio.is_selected():
            radio.click()
        logandscreen.info(f"Selected radio → {locator}")

    def is_selected(self, locator):
        el = self._get(locator, EC.presence_of_element_located)
        return el.is_selected()

    def toggle_checkbox(self, locator, should_be_checked=True):
        cb = self._get(locator, EC.element_to_be_clickable)
        current = cb.is_selected()
        if (should_be_checked and not current) or (not should_be_checked and current):
            cb.click()
            action = "Checked" if should_be_checked else "Unchecked"
            logandscreen.info(f"{action} checkbox → {locator}")

    # ── Aliases for better readability in page objects ───────────────────────
    enter_name = send_keys
    enter_email = send_keys
    enter_phone = send_keys  # ← added (fixes your AttributeError)
    enter_address = send_keys  # ← added (fixes your AttributeError)
    clear_and_send_keys = send_keys  # alias for clarity

    # ── Extra helpful methods ────────────────────────────────────────────────
    def is_visible(self, locator, timeout=5):
        try:
            self._get(locator, EC.visibility_of_element_located, timeout=timeout)
            return True
        except TimeoutException:
            return False

    def scroll_to_element(self, locator):
        el = self._get(locator, EC.presence_of_element_located)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
        logandscreen.info(f"Scrolled to → {locator}")

    def hover(self, locator):
        el = self._get(locator, EC.visibility_of_element_located)
        self.actions.move_to_element(el).perform()
        logandscreen.info(f"Hovered → {locator}")

    def is_element_clickable(self, locator):
        try:
            self.wait.until(EC.element_to_be_clickable(locator))
            return True
        except:
            return False

'''
The base class is the core component of the Pytest automation framework.
It contains common Selenium actions like click, select, and send keys, which are reused across pages.
This helps avoid duplication of Selenium code in both page classes and test files.”
'''
=======
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


class SeleniumBase:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def send_keys(self, locator, text):
        elem = self.wait.until(EC.visibility_of_element_located(locator))
        elem.clear()
        elem.send_keys(text)

    def select_by_visible_text(self, locator, text):
        dropdown = self.wait.until(EC.element_to_be_clickable(locator))
        Select(dropdown).select_by_visible_text(text)

    def get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def select_by_text(self, locator, visible_text):
        dropdown = self.wait.until(EC.presence_of_element_located(locator))
        Select(dropdown).select_by_visible_text(visible_text)

    def select_radio(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        if not element.is_selected():
            element.click()
>>>>>>> 912e99b1c828b5868728f562c0d0d87e3086a89d
