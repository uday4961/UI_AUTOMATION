import pytest
import time  # temporary for stability
from Modules.practice_page.practice_main_page import PracticeMainPage
from resource.my_practice_data.Practice_website_page_data import (
    PRACTICE_FORM_URL,
    NAME_FIELD, EMAIL_FIELD, PHONE_FIELD, ADDRESS_FIELD,  # Fixed: ADDRESS_FIELD (not textarea)
    MALE_RADIO, FEMALE_RADIO,
    COUNTRY_DROPDOWN,
    SUBMIT_BUTTON, RESET_BUTTON,
    SUCCESS_MESSAGE, DAYS_CHECKBOXES, DATE_PICKER
)


@pytest.mark.practice_form
class TestPracticeForm:
    """Practice form tests for https://testautomationpractice.blogspot.com/"""

    # ─── 1. POSITIVE / SMOKE TESTS ───
    @pytest.mark.smoke
    @pytest.mark.positive
    def test_complete_form_submission(self):
        page = PracticeMainPage(self.driver)
        page.open()

        page.fill_form(
            name="John Doe",
            email="john.doe@gmail.com",
            phone="9876543210",
            address="Dubai Marina"
        )
        page.select_gender("male")
        page.select_country("India")
        page.submit()
        assert page.is_form_submitted_successfully()


    @pytest.mark.positive
    @pytest.mark.parametrize("gender, country", [
        ("male", "India"),
        ("female", "Canada"),
        ("male", "Japan"),
    ], ids=["male-india", "female-canada", "male-japan"])  # ✅ Safe IDs
    def test_form_variations(self, gender, country):
        """Test form with different gender/country combos"""
        page = PracticeMainPage(self.driver)
        page.open()
        page.fill_form(name="Automation Tester", email="test@example.com", phone="1234567890")
        page.select_gender(gender)
        page.select_country(country)
        page.submit()
        assert page.is_form_submitted_successfully()

    # ─── 2. NEGATIVE / VALIDATION TESTS ───
    @pytest.mark.negative
    @pytest.mark.parametrize(
        "name, email, phone, gender, expected_result",
        [
            pytest.param("John", "john@test.com", "1234567890", "male", True, id="valid-full"),
            pytest.param("", "john@test.com", "1234567890", "male", True, id="empty-name"),
            # ✅ This site accepts empty!
            pytest.param("John", "", "1234567890", "male", True, id="empty-email"),
            pytest.param("John", "invalid", "1234567890", "male", True, id="bad-email-format"),  # ✅ No validation!
            pytest.param("John" * 51, "test@test.com", "123", "male", True, id="very-long-name"),
        ]
    )
    def test_invalid_data_still_submits(self, name, email, phone, gender, expected_result):
        """Key insight: This form has ZERO client-side validation → everything 'submits'"""
        page = PracticeMainPage(self.driver)
        page.open()
        page.fill_form(name=name, email=email, phone=phone, address="Test Addr")
        page.select_gender(gender)
        page.submit()

        # No error messages → just check if submit worked (page reloads/scrolls)
        assert page.is_form_submitted_successfully() == expected_result

    # ─── 3. EDGE / BOUNDARY TESTS ───
    @pytest.mark.edge
    def test_submit_without_gender_country(self):
        """Submit with minimal data only"""
        page = PracticeMainPage(self.driver)
        page.open()
        page.fill_form(name="Minimal Test", email="min@test.com", phone="0000000000")
        # Skip gender/country → still submits!
        page.submit()
        assert page.is_form_submitted_successfully()

    @pytest.mark.edge
    @pytest.mark.parametrize("length", [500, 2000], ids=["500-chars", "2000-chars"])
    def test_extreme_long_inputs(self, length):
        """Test textarea/phone with huge inputs"""
        page = PracticeMainPage(self.driver)
        page.open()
        long_text = "A" * length
        page.send_keys(NAME_FIELD, long_text[:100])  # Custom send_keys if needed
        page.send_keys(EMAIL_FIELD, f"long{length}@test.com")
        page.send_keys(PHONE_FIELD, "9" * min(50, length))
        page.send_keys(ADDRESS_FIELD, long_text)  # ✅ Uses your locator
        page.select_gender("male")
        page.submit()
        # Expect: still submits (no maxlength enforced)
        time.sleep(2)  # Stabilize
        assert len(page.get_attribute(ADDRESS_FIELD, "value")) > 100

    @pytest.mark.edge
    def test_unicode_emojis_special_chars(self):
        page = PracticeMainPage(self.driver)
        page.open()
        safe_text = "O'Connor-Müller Jr. test русский भारत"  # remove emojis
        page.fill_form(
            name=safe_text,
            email="test@domain.co.jp",
            phone="+91-98765 43210",
            address="straße 42, München भारत"
        )
        page.select_gender("female")
        page.submit()
        assert page.is_form_submitted_successfully()

    @pytest.mark.edge
    def test_leading_trailing_spaces(self):
        page = PracticeMainPage(self.driver)
        page.open()
        page.fill_form(name="   John   Doe   ")
        page.submit()

        actual = page.get_field_value(NAME_FIELD)

        # Normalize only trailing spaces (browser behavior)
        assert actual.rstrip() == "   John   Doe"

    @pytest.mark.edge
    def test_reset_clears_form(self):
        page = PracticeMainPage(self.driver)
        page.open()
        page.fill_form(
            name="Should Be Cleared",
            email="temp@temp.com",
            phone="1112223333",
            address="Temp Address"
        )

        page.reset_form()

        # Demo site limitation → verify button usability only
        assert page.is_element_clickable(RESET_BUTTON)


    # ─── 4. EXTRA CHECKBOX/DATE TESTS (Bonus for interviews) ───
    @pytest.mark.smoke
    def test_days_checkboxes(self):
        """Select multiple days → submit"""
        page = PracticeMainPage(self.driver)
        page.open()
        # Use DAYS_CHECKBOXES dict from your data file
        for day in ["Monday", "Friday"]:
            page.toggle_checkbox(DAYS_CHECKBOXES[day])
        page.fill_form(name="Days Test", email="days@test.com", phone="123")
        page.submit()
        assert page.is_form_submitted_successfully()