'''
PYTEST + UI FRAMEWORK – INTERVIEW CORE NOTES (CLEAN & FINAL)
🔹 What is Pytest?
Pytest is a Python testing framework that enables reusable, maintainable, and scalable automation
using fixtures, parameterization, and markers.

🔹 Pytest Core Concepts (ONLY WHAT MATTERS)
1️⃣ Fixtures

Purpose: Setup & teardown

@pytest.fixture
def setup():
    # before test
    yield
    # after test


Key points:

Code before yield → setup
Code after yield → teardown
If fixture setup fails → test does NOT run, teardown does NOT run

🎤 Interview line:  Fixtures control test execution flow by handling setup before the
 test and teardown after the test using yield.

2️⃣ Fixture Scope

Controls how often fixture runs:

Scope	Runs
function	Every test
class	Once per class
module	Once per file
session	Once per test run

🎤 Interview line:  Fixture scope controls lifecycle and optimizes performance.

3️⃣ conftest.py

Why it exists:
Centralized fixture
Auto-discovered by Pytest
No imports needed

🎤 Interview line:I use conftest.py to centralize fixtures and setup/teardown logic,
 keeping tests clean and reusable.

4️⃣ Parameterization: Runs same test with multiple data.

@pytest.mark.parametrize("a,b", [(1,2),(3,4)])
def test_add(a,b):
    pass


🎤 Interview line: Parameterization avoids duplicate test code and improves coverage.

5️⃣ Markers

Used to group/select tests.

@pytest.mark.smoke
@pytest.mark.regression

Run:pytest -m smoke

🎤 Interview line:
Markers allow selective execution like smoke or regression testing.

6️⃣ skip vs xfail
skip	xfail
Test not executed	Test executed
Feature not ready	Known bug

🎤 Interview line: skip is used when a test should not run, xfail is used when failure is expected.

7️⃣ yield vs return

yield → setup + teardown
return → only data, no teardown

🎤 Interview line: yield supports teardown, return does not.

🔹 UI Framework – CORE ARCHITECTURE
🔸 Base Class (selenium_base.py)

MOST IMPORTANT FILE

Does:
click(), send_keys(), get_text()
Explicit waits
Exception handling
Logging & screenshots

🎤 Interview line: The base class centralizes all reusable Selenium actions, ensuring DRY,
stability, and clean tests.

🔸 Page Object Model (POM): Page Object Model means one webpage equals one class containing locators
and page actions.

Rules:
No Selenium code in tests
Page objects call base methods
Tests call page methods only

🎤 Interview line: POM separates test logic from UI logic, improving maintainability.

🔸 Test Files

Contain ONLY:
Test flow
Assertions
Markers
Parameterization

🎤 Interview line: Tests read like business scenarios, not Selenium scripts.

🔸 Utilities

Provide:

Logging
Screenshots
Helpers
Date/time utilities

🎤 Interview line: Utilities handle cross-cutting concerns reused across the framework.

🔸 config.yaml

Why used:

Browser
Timeout
URLs
Environment configs

🎤 Interview line: Configuration is externalized for flexibility across environments.

🔸 pytest.ini

Used for:
Marker registration
Global pytest config

🎤 Interview line: pytest.ini centralizes pytest configuration and avoids marker warnings.


Page Object Model (POM):

POM is a framework design pattern where each web page is represented as a separate class.
One webpage = one class, which contains all locators and page actions.

Base Class:

The base class is the core of the framework.
It contains all reusable Selenium actions and configurations so that raw Selenium code is not written
 in page or test files, avoiding duplication and making tests clean, maintainable, and scalable.

conftest.py:

conftest.py is a centralized configuration file that manages fixtures and setup/teardown using yield.
It helps avoid duplication and improves reusability across tests.

MOCK INTERVIEW:

1. Pytest is a powerful Python testing framework that enables reusable, maintainable, and
scalable automation using fixtures, parameterization, and markers.

2. Fixtures control test execution flow by handling setup before the test and teardown after the test using yield.

3. If a fixture fails, the test that depends on it will not execute and will be marked as failed or error.

4. @pytest.fixture is used to create setup/teardown logic.
   @pytest.mark.usefixtures is used to apply that fixture to multiple tests or a class.

6. yield is used in fixtures to handle both setup and teardown,
   whereas return only sends data to the test without teardown support.

7. Markers are tags used to group tests like smoke, regression, and control execution.

8. if yield is missing in a fixture-  Teardown will not execute; only setup runs.

9. autouse=True?  Automatically applies the fixture to all tests without explicitly calling it.

10. Where do you define browser setup?  - In conftest.py using a fixture.

11. fixture vs normal setup: Fixtures are safer than setup functions because
 teardown always executes, even on test failure.


UI Framework Execution Flow:

When we run a UI test, Pytest starts first, reads pytest.ini, and discovers tests.
Then conftest.py is loaded, and fixtures handle browser setup before the test.

The test calls page object methods, not Selenium directly.
The page object delegates actions to the Base class, which handles waits, clicks, logging, and screenshots.
Selenium then interacts with the actual browser.

After assertions are done, fixture teardown runs, captures screenshots, and closes the browser.


🔹 Flow Diagram (MEMORIZE)
Test
 ↓
Page Object
 ↓
Base Class
 ↓
Selenium WebDriver
 ↓
Browser


'''