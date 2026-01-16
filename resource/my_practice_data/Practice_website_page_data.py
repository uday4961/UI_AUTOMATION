from selenium.webdriver.common.by import By


# ── URL ────────────────────────────────────────────────────────────────
PRACTICE_FORM_URL = "https://testautomationpractice.blogspot.com/"


# ── Form Fields ────────────────────────────────────────────────────────
NAME_FIELD       = (By.ID,    "name")
EMAIL_FIELD      = (By.ID,    "email")
PHONE_FIELD      = (By.ID,    "phone")
ADDRESS_FIELD    = (By.ID,    "textarea")       # or (By.NAME, "address") if id changes

# ── Radio Buttons ──────────────────────────────────────────────────────
MALE_RADIO       = (By.ID,    "male")
FEMALE_RADIO     = (By.ID,    "female")

# ── Checkboxes (Days of the week) ──────────────────────────────────────
# Very useful – most people miss these initially
SUNDAY_CHECK     = (By.ID,    "sunday")
MONDAY_CHECK     = (By.ID,    "monday")
TUESDAY_CHECK    = (By.ID,    "tuesday")
WEDNESDAY_CHECK  = (By.ID,    "wednesday")
THURSDAY_CHECK   = (By.ID,    "thursday")
FRIDAY_CHECK     = (By.ID,    "friday")
SATURDAY_CHECK   = (By.ID,    "saturday")

# Alternative: all days in a list for easier looping
DAYS_CHECKBOXES = {
    "Sunday":   (By.ID, "sunday"),
    "Monday":   (By.ID, "monday"),
    "Tuesday":  (By.ID, "tuesday"),
    "Wednesday": (By.ID, "wednesday"),
    "Thursday": (By.ID, "thursday"),
    "Friday":   (By.ID, "friday"),
    "Saturday": (By.ID, "saturday"),
}

# ── Dropdowns ──────────────────────────────────────────────────────────
COUNTRY_DROPDOWN = (By.ID,    "country")
# COLORS_DROPDOWN  = (By.ID,    "colors")     # if you want to automate multiple selects later

# ── Date Picker (common field on this form) ────────────────────────────
DATE_PICKER      = (By.ID,    "datepicker")

# ── Buttons ────────────────────────────────────────────────────────────
SUBMIT_BUTTON    = (By.XPATH,  "//button[contains(text(), 'Submit')]")
RESET_BUTTON     = (By.XPATH,  "//button[contains(text(), 'Reset')]")
# More robust alternatives if text changes:
# SUBMIT_BUTTON  = (By.CSS_SELECTOR, "button.btn.btn-primary")   # check dev tools
# SUBMIT_BUTTON  = (By.ID, "submit")                             # sometimes has id

# ── Result / Validation ────────────────────────────────────────────────
# Note: this site usually doesn't show a clear success <p> — often just reloads or alert
SUCCESS_MESSAGE  = (By.XPATH,  "//*[contains(text(), 'success') or contains(text(), 'Success') or contains(text(), 'submitted')]")
# Better alternatives:
FORM_TITLE_AFTER = (By.XPATH,  "//h2[contains(text(), 'Automation')]")  # check if page reloaded
ALERT_TEXT       = None   # handle via driver.switch_to.alert if needed

# ── Other common elements on the page (optional) ───────────────────────
DOUBLE_CLICK_BTN = (By.XPATH,  "//button[text()='Copy Text']")   # or similar