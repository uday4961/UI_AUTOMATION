'''

PYTEST – 1 PAGE CHEAT SHEET (INTERVIEW READY)

🔹 What is Pytest?
A Python testing framework for simple, scalable automation using fixtures, parameterization, and markers.

🔹 Test Discovery Rules
Files: test_*.py or *_test.py
Functions: test_*
Classes: Test* (no __init__)

🔹 Fixture
Purpose: Setup & teardown
@pytest.fixture
def setup():
    print("before")
    yield
    print("after")

Execution Order
Code before yield → setup
Code after yield → teardown

Interview line:  “Fixtures replace setup/teardown methods and promote reusable test setup.”

🔹 Fixture Scope : Controls how often a fixture runs.
Scope	    Runs
function	Every test
class    	Once per class
module	    Once per file
session  	Once per run
@pytest.fixture(scope="module")

🔹 conftest.py

Shared fixtures
Auto-discovered
No imports needed

🔹 Parameterization : Run same test with multiple data.
“Parameterization avoids duplicate test code and improves coverage.”

@pytest.mark.parametrize("a,b", [(1,2),(3,4)])
def test_add(a,b):
    pass

🔹 Markers : Markers are tags used to group or select tests

Tag tests:
@pytest.mark.smoke
@pytest.mark.regression


Run: pytest -m smoke

🔹 skip

Skip test completely:
@pytest.mark.skip(reason="Not ready")

🔹 xfail (Expected Failure)
@pytest.mark.xfail(reason="Known bug")

❌ skip → test not executed
✔ xfail → test executed but failure is expected

✔ Test runs
✔ Failure does NOT fail build

🔹 assert
Validation:
assert status_code == 200

🔹 autouse Fixture
Runs automatically:
@pytest.fixture(autouse=True)

🔹 Important Pytest Commands
Command	Purpose
pytest -v    	Verbose output
pytest -s	   Show print statements
pytest -m smoke	Run marked tests
pytest -k login	Run tests matching keyword
pytest -x	    Stop on first failure

🎯 PYTEST TRICK INTERVIEW QUESTIONS (WITH ANSWERS)
Q1️⃣ What happens if fixture fails?

❌ Test is skipped
❌ Teardown does NOT run

Q2️⃣ Difference between skip and xfail?
skip	                    xfail
Test not executed	        Test executed
Used for not-ready tests	Used for known bugs

Q3️⃣ Can we use multiple fixtures in one test?

✅ YES
def test_demo(setup, login):
    pass

Q4️⃣ Can fixtures return values?
✅ YES

@pytest.fixture
def token():
    return "abc"

Q5️⃣ What if assert fails?

❌ Test fails
❌ Build fails (unless xfail)

Q6️⃣ What is autouse fixture?
Runs automatically without passing as parameter.

Q7️⃣ Can we parameterize fixtures?
✅ YES

@pytest.fixture(params=[1,2])
def data(request):
    return request.param

Q8️⃣ What is pytest.ini used for?
Register markers
Global configs

Q9️⃣ Order of execution?
Fixtures → Test → Teardown

Q🔟 Why avoid test order?
Tests should be independent.

Q1️⃣1️⃣ What happens if xfail test passes?
⚠️ Reported as XPASS

Q1️⃣2️⃣ Can we skip dynamically?

✅ YES
pytest.skip("reason")

Q1️⃣3️⃣ Difference: setup method vs fixture?
Fixture is reusable and flexible.

Q1️⃣4️⃣ What is -k option?
Runs tests matching keyword.

Q1️⃣5️⃣ How to stop after first failure?
pytest -x

🏁 FINAL ONE-LINE INTERVIEW ANSWER

“I use Pytest fixtures for setup/teardown, parameterization for data-driven tests, markers for
selective execution, and skip/xfail for test control.”



SELENIUM BASE FILE – INTERVIEW NOTES (CORE OF FRAMEWORK)
🔹 1️⃣ Purpose of This File (MOST IMPORTANT)
What it is

✔ Heart / backbone of the framework

What it does

Contains all reusable Selenium actions
Removes Selenium code from tests
Handles waits, logging, screenshots, exceptions

Why interviewers love this

Clean tests
Low maintenance
High stability

🎤 Interview line (MEMORIZE)

This base class centralizes all reusable Selenium operations so that page objects and tests remain
clean and maintainable.

🔹 2️⃣ Constructor (__init__) – Dependency Injection
def __init__(self, driver, timeout=10):
    self.driver = driver
    self.wait = WebDriverWait(driver, timeout)

Key points

✔ Driver is passed, not created
✔ Explicit wait initialized once
✔ Timeout is configurable

Why this is important

No hard waits
No duplicate wait objects
Flexible execution

🎤 Interview line

We inject the WebDriver into the base class and initialize explicit waits centrally to avoid
repetition and hard waits.

🔹 3️⃣ _get() – Centralized Wait & Error Handler ⭐ (MOST IMPORTANT)
def _get(self, locator, condition):

What this method handles

✔ Waiting logic
✔ Exception handling
✔ Screenshot capture
✔ Error logging

On failure
Logs errors
Takes screenshot
Fails the test safely
Why interviewers like this
DRY principle

One fix = framework-wide fix

🎤 Interview line

We use a private helper method to handle waits, exceptions, and screenshots in one place,
 enforcing DRY and improving test stability.

🔹 4️⃣ Click Operation
def click(self, locator):

What it ensures

✔ Element is clickable
✔ No timing issues
✔ Logged action

🎤 Interview line

Click operations are wrapped with explicit waits to avoid synchronization issues.

🔹 5️⃣ Send Keys Operation
def send_keys(self, locator, text):

Key features

✔ Waits for visibility
✔ Clears existing value
✔ Enters new text
✔ Logs input

Aliases (Readability)
enter_name()
enter_email()

🎤 Interview line

Input actions are standardized to ensure visibility, clean input, and readable page methods.

🔹 6️⃣ Get Text Operation
def get_text(self, locator):

Why this matters

✔ Reads only visible text
✔ Returns clean value
✔ Logged extraction

🎤 Interview line

Text retrieval is centralized to ensure consistent and reliable validations.

🔹 7️⃣ Dropdown Handling
def select_by_text(self, locator, visible_text):

Key points

✔ Uses Selenium Select class
✔ Waits before selection
✔ Clean logging

🎤 Interview line

Dropdown selection is abstracted to handle standard HTML selects reliably.

🔹 8️⃣ Radio Button Handling
def select_radio(self, locator):

Why this is safe

✔ Checks selection state
✔ Avoids unnecessary clicks
✔ Reduces flakiness

🎤 Interview line

Radio buttons are selected safely by verifying their state before interaction.

🔹 9️⃣ Logging & Screenshot Integration
logandscreen.info()
logandscreen.error()
logandscreen.screenshot()

Why this is critical

✔ Full execution trace
✔ Easy debugging
✔ Failure evidence

🎤 Interview line

Logging and screenshots are integrated into the base layer to provide complete execution visibility.

🧠 ONE-LINE INTERVIEW SUMMARY (MUST MEMORIZE)

SeleniumBase is the core class of our framework that provides reusable, waited, and logged Selenium
actions with centralized exception handling and automatic screenshots, ensuring stable and maintainable automation.


How Page Object uses this base:

What is Page Object Model (POM)?

Simple definition:

Page Object Model means one Python class = one web page,
and that class contains locators + actions of that page only.

👉 Tests do NOT touch Selenium directly.

🔹 Where does SeleniumBase fit?

Think like this:

SeleniumBase  →  gives HOW to do actions
Page Object   →  gives WHAT to do on a page
Test Case     →  gives WHEN to do

🔹 Structure (Very Clear)
base/
 └── selenium_base.py      # HOW (click, send_keys, wait)

pages/
 └── booking_page.py       # WHAT (enter city, submit)

tests/
 └── test_booking.py       # WHEN (test flow)

🔹 Step 1: Page Object inherits SeleniumBase
# pages/booking_page.py
from base.selenium_base import SeleniumBase
from selenium.webdriver.common.by import By

class BookingPage(SeleniumBase):
    pass

Why inheritance?

👉 So Page Object automatically gets:

click()
send_keys()
get_text()
waits
screenshots
logging

🎤 Interview line:

Page objects extend SeleniumBase to reuse common Selenium actions.

🔹 Step 2: Page Object contains ONLY locators
class BookingPage(SeleniumBase):

    FROM_CITY = (By.ID, "fromcity")
    DEST_CITY = (By.ID, "destcity")


👉 No Selenium logic here
👉 Only page-specific elements

🔹 Step 3: Page Object contains ONLY page actions
class BookingPage(SeleniumBase):

    FROM_CITY = (By.ID, "fromcity")
    DEST_CITY = (By.ID, "destcity")

    def enter_from_city(self, city):
        self.send_keys(self.FROM_CITY, city)

    def enter_destination_city(self, city):
        self.send_keys(self.DEST_CITY, city)

Key point:

❌ No driver.find_element()
✅ Uses base methods

🎤 Interview line:

Page methods call base actions instead of raw Selenium.

🔹 Step 4: Test uses Page Object ONLY
# tests/test_booking.py
from pages.booking_page import BookingPage

def test_hotel_booking(driver):
    page = BookingPage(driver)

    page.enter_from_city("Mumbai")
    page.enter_destination_city("Kolkata")


👉 Test reads like business flow
👉 Zero Selenium code in test

🎤 Interview line:

Tests interact with page methods, not Selenium directly.

🔹 Who creates the driver?

❗ NOT Base
❗ NOT Page

✔ Fixture creates driver
✔ Driver is injected into Page

page = BookingPage(driver)


🎤 Interview line:

WebDriver is created in fixtures and injected into pages.

🔹 Flow Diagram (MEMORIZE)
Test
 ↓
Page Object
 ↓
SeleniumBase
 ↓
Selenium WebDriver

🔹 Why this design is powerful?

✅ Clean tests
✅ Reusable code
✅ Easy maintenance
✅ Less flakiness
✅ Interview-friendly design

🧠 ONE-LINE INTERVIEW ANSWER (FINAL)

In Page Object Model, each page is represented as a class that contains locators
and page-specific actions, while all Selenium interactions are handled by a
common SeleniumBase class, keeping tests clean and maintainable.

'''


'''
api_automation_framework/
│
├── base/
│   └── api_base.py
│
├── modules/          ← (a.k.a Page / Service layer)
│   └── posts_api.py
│
├── resources/        ← test data & endpoints
│   └── posts_api_data.py
│
├── tests/
│   └── test_posts_api.py
│
├── utilities/
│   ├── logger.py
│   ├── retry_handler.py
│   ├── schema_validator.py
│   └── helpers.py
│
├── reports/
│   └── report.html
│
├── conftest.py
├── config.yaml
├── pytest.ini
├── requirements.txt
└── README.md

base/ → Core Engine (MOST IMPORTANT)
base/api_base.py

Purpose : Contains all HTTP methods

One place for:
GET,POST,PUT,PATCH,DELETE

Handles:
Retry
Timeout
Logging

Example Responsibility
response = self.session.get(url)


🎤 Interview line:

Base layer centralizes all reusable HTTP operations to avoid duplication and ensure consistency.


2. modules/ → Business Logic Layer
modules/posts_api.py

Purpose: 

API-specific operations
Uses base methods
No raw requests code

Example
def get_single_post(self, post_id):
    return self.get(f"/posts/{post_id}")

🎤 Interview line: Modules encapsulate API business logic and call base HTTP methods.


3. resources/ → Test Data Layer
resources/posts_api_data.py

Contains
Endpoints
Payloads
Query params
Expected keys
Expected status codes

Why important?

No hardcoded data in tests
Easy maintenance

🎤 Interview line: Resource files store static test data separately to keep tests clean.

4. tests/ → Validation Layer
tests/test_posts_api.py

Contains:
Test cases only
Assertions
Markers
Parameterization

Example
def test_get_post(posts_api):
    response = posts_api.get_single_post(1)
    assert response.status_code == 200

🎤 Interview line:  Tests validate API behavior using modules and resource data.


5. utilities/ → Support Tools
utilities/
├── logger.py
├── retry_handler.py
├── schema_validator.py

logger.py           -  File + console logging
retry_handler.py    - Retry on failures (5xx, timeout)
schema_validator.py - JSON schema validation

🎤 Interview line: Utilities provide cross-cutting support like logging, retries, and schema validation.


6.conftest.py → Test Control Center
Purpose

Global fixtures
Setup / teardown
Base URL fixture
API client fixture

Example
@pytest.fixture
def posts_api():
    return PostsAPI(BASE_URL)

🎤 Interview line: conftest.py manages shared fixtures and configuration for all tests.



7. config.yaml → Environment Config
base_url: https://jsonplaceholder.typicode.com
timeout: 10
retries: 3

Why?
Change env without touching code
Supports dev / qa / prod

🎤 Interview line:Configuration is externalized using YAML for flexibility.


8. pytest.ini → Pytest Control File

Contains

Marker registration
Logging setup
Report config

[pytest]
markers =
    smoke
    regression
    sanity

🎤 Interview line: pytest.ini centralizes pytest configuration and marker definitions.

9. requirements.txt → Dependencies
pytest
requests
pyyaml
jsonschema
pytest-html

🎤 Interview line: requirements.txt ensures consistent dependency installation.

10.README.md → Framework Explanation

Contains
Framework overview
How to run tests
Folder explanation

🎤 Interview line: README documents framework usage and design decisions.

This is a layered API automation framework where base handles HTTP operations
, modules encapsulate API logic, resources store test data, utilities provide
 support services, and tests focus only on validation.
 
 
 
1️⃣ HOW TO EXPLAIN THIS FRAMEWORK IN 2 MINUTES (SCRIPT)

🎤 Start like this (10 seconds)
I have designed a modular API automation framework using Pytest and Requests, 
following a layered architecture to ensure maintainability, reusability, and scalability.

🎤 Architecture overview (30 seconds)

The framework is divided into clear layers:

Base layer handles all reusable HTTP methods like GET, POST, PUT, PATCH, and DELETE.
Module layer contains API-specific business logic.
Resource layer stores endpoints, payloads, and expected responses.
Test layer contains validations and assertions only.
Utilities layer provides logging, retry handling, and schema validation.
conftest.py manages global fixtures and setup.

🎤 Flow explanation (30 seconds)

When a test runs, pytest loads fixtures from conftest.py, initializes the API client, 
then the test calls a module method.
The module delegates the request to the base layer, which executes the HTTP 
call with retries, timeouts, and logging enabled.
The response flows back to the test for validation.

🎤 Key design decisions (30 seconds)

I avoided hardcoding by using YAML configuration files.
I centralized logging and retry logic to improve stability.
JSON schema validation ensures response structure validation, not just status codes.

🎤 End strong (20 seconds)

This design keeps tests clean, reduces duplication, and makes the framework easy 
to extend for new APIs or environments.

        pytest command
              │
              ▼
        pytest.ini
   (markers, logs, paths)
              │
              ▼
         conftest.py
 (fixtures, config, setup/teardown)
              │
              ▼
         Test Layer
     (assertions only)
              │
              ▼
     Module / Page Layer
 (business logic, endpoints,
   page actions – NO asserts)
              │
              ▼
          Base Layer
 (selenium_base / api_base)
              │
              ▼
        Utilities Layer
 (logging, retry, screenshots,
  schema validation, helpers)
              │
              ▼
     External System
 (Browser / API Server)



UI

pytest run
   │
   ▼
config.yaml
   │
   │ Loads configuration: browser, timeout, base_url
   ▼
conftest.py
   │
   │ Initializes fixtures:
   │ - Launch browser
   │ - Assign driver to tests
   │ - Handles setup/teardown
   ▼
tests/test_dummy_website.py
   │
   │ Calls page methods
   │ Contains assertions/markers/parameterization
   ▼
modules/dummy_website/dummy_website_page.py
   │
   │ Contains page objects / business actions
   │ Calls SeleniumBase methods
   ▼
base/selenium_base.py
   │
   │ Performs:
   │ - WebDriver waits
   │ - Click, send_keys, dropdown, radio
   │ - Exception handling
   │ - Logging and screenshots
   ▼
utilities/utility_tools.py
   │
   │ Supports base and pages:
   │ - Create logs folder
   │ - Take screenshots
   │ - Date-time utilities
   │ - JSON helpers
   ▼
logs/
   │
   │ Stores execution logs & screenshots
   ▼
pytest reporting
   │
   │ HTML/console report
   ▼
Assertions executed → Test pass/fail





Base Class → “Centralizes Selenium operations, ensures DRY, handles waits, exceptions, screenshots.”
Page Object → “Encapsulates business logic, keeps tests clean.”
Tests → “Call page methods, handle assertions, markers, parameterization.”
Utilities → “Reusable support like logging, screenshots, and date-time functions.”
Workflow Flow → “Tests → Page → Base → Utilities → Logs → Assertions → Reports.”


┌─────────────────────────┐
│       Pytest Runner      │
│  (discovers tests)       │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│     config.yaml          │
│ (browser, timeout, URL) │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│      conftest.py         │
│ (Fixtures: setup/teardown│
│  browser driver, session)│
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│  Tests (tests/)          │
│ - Calls page objects     │
│ - Handles assertions     │
│ - Uses markers/param     │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│ Page Objects (modules/) │
│ - Encapsulate locators   │
│ - Encapsulate business  │
│   actions (enter, click)│
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│ Base Class (base/)       │
│ - Selenium operations    │
│   click, send_keys       │
│ - Explicit waits         │
│ - Error handling         │
│ - Logging & screenshots  │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│ Utilities (utilities/)  │
│ - Logging                │
│ - Screenshots           │
│ - Helper functions       │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│ Logs & Reports          │
│ - Logs/Execution trace  │
│ - Screenshots           │
│ - HTML Reports          │
└─────────────────────────┘

“When pytest runs, it first loads configuration and triggers fixtures from conftest.py to setup
 the browser. Tests call page objects, which in turn use the Selenium base class for clicks, inputs,
  waits, and logging. Utilities handle screenshots and folder creation. Finally, logs and reports are 
  generated, and browser closes via fixture teardown.”
  

'''


'''
Page Object Model (POM) – Simplified
Concept

POM is a design pattern in Selenium/UI automation.
Idea: Separate the test logic from the page structure (locators + methods).
Each page gets a Page Class containing:
Locators – all web elements on the page.
Page Methods – actions you can perform on the page.
Test classes use page objects instead of raw Selenium commands.

Why POM?

Improves maintainability – if locators change, only the page class updates.
Improves readability – tests read like business flow, not raw Selenium commands.
Reduces code duplication – reusable page methods.
How It Works with Your Framework

1️⃣ Base Class (SeleniumBase)

Contains all reusable Selenium actions: click(), send_keys(), get_text().
Handles waits, exceptions, logging, screenshots.

2️⃣ Page Class (DummyWebsite)

Inherits from SeleniumBase.
Stores locators in a separate dummy_website_page_data.py.
Defines business actions using base methods:

def enter_name(self, fname):
    self.enter_text(fname, first_name_locator)


3️⃣ Test Class (test_dummy_website.py)

Uses page objects to perform tests.

Example:

dw = DummyWebsite(self.driver)
dw.enter_name("John")
dw.enter_email("Jenny@gmail.com")

Flow:

Test Class → Page Object → SeleniumBase → WebDriver → Browser

POM Diagram (Simple)
 ┌─────────────┐
 │ Test Class  │   <- Business flow & assertions
 └─────┬───────┘
       │ uses
       ▼
 ┌─────────────┐
 │ Page Object │   <- Page locators + actions
 └─────┬───────┘
       │ inherits
       ▼
 ┌─────────────┐
 │ SeleniumBase│   <- Generic Selenium actions, waits, logging
 └─────┬───────┘
       │ uses
       ▼
 ┌─────────────┐
 │ WebDriver   │   <- Actual browser automation
 └─────────────┘

“Page Factory is mainly a Java concept and is not officially supported in Selenium Python.
In Python, we usually use the Page Object Model with direct locators instead.”

I handle waits using explicit waits in the base class.
Before any Selenium action like click or send keys, the element is waited for specific conditions
 uch as visibility or clickability.
This avoids hard-coded sleeps and makes the tests more stable and reliable.”


1️⃣ Base File (Selenium Base / Base Page)
Core backbone of the framework

Contains all reusable Selenium actions (click, send keys, waits, actions, screenshots, exception handling)
Every action uses explicit waits, logging, and failure handling
Purpose: Avoid duplicate Selenium code and centralize behavior changes

2️⃣ Data / Locator File

Stores all element locators in one place
Example: (By.ID, "username")
Purpose: UI changes require updating only one file, not multiple pages or tests

3️⃣ Page Files (Page Object Model)

Inherit from the base class
Contain only page-specific business actions
No raw Selenium code
Purpose: Define how to interact with a page, not how Selenium works

4️⃣ Test Files

Contain only test logic and assertions
Use page methods, never Selenium directly
Purpose: Tests are readable, business-focused, and easy to maintain

5️⃣ conftest.py

Manages browser setup/teardown
Provides shared fixtures and failure handling (screenshots, logs)
Runs automatically
Purpose: Central control for test lifecycle

6️⃣ Utility Files

Common helpers like logging, screenshots, file handling
Purpose: Keep base and page files clean

7️⃣ pytest.ini

Controls pytest configuration (markers, verbosity, reports)
Purpose: Consistent test execution

8️⃣ config.yaml

External environment configuration (browser, URLs, timeouts, headless mode)
Purpose: Change environment settings without touching code


flow of the test:

“When I start a test run, Pytest first reads pytest.ini to understand markers, defaults, 
and test paths, then discovers all test files.

Next, configuration is loaded from config.yaml, which defines browser type, timeouts, and base URL.

Pytest then loads conftest.py, where fixtures initialize the WebDriver and perform setup like
 logging and screenshot configuration.
 
When a test runs, it calls high-level page methods from the Page Object layer, 
which contains business actions only.

These page methods internally use reusable Selenium actions from the base class,
 where every interaction is handled with explicit waits, exception handling, logging, and screenshots on failure.
 
Utility modules support cross-cutting concerns like log formatting, folder creation, and screenshot capture.

Assertions are performed in the test layer to validate UI behavior.

If a test fails, Pytest marks it as failed, captures logs and screenshots automatically,
 and then the fixture handles browser teardown.”
'''

