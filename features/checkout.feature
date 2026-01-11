Feature: Checkout Information Validation
  As a user interacting with the checkout form
  I want to be notified if I miss required fields
  So that I can ensure my delivery information is correct

  # Background คือสิ่งที่ต้องทำก่อนทุก Scenario (Login -> Add Item -> Go to Checkout)
  Background:
    Given the user is logged in and on the checkout information page

  # 1. Happy Path (Normal Flow)
  Scenario: User fills all information correctly
    When the user enters "John" as first name
    And the user enters "Doe" as last name
    And the user enters "12345" as postal code
    And the user clicks continue
    Then the user should be redirected to the overview page

  # 2. Happy Path (Alternative inputs)
  Scenario: User fills information with special characters
    When the user enters "J@ne" as first name
    And the user enters "D-oe" as last name
    And the user enters "99999" as postal code
    And the user clicks continue
    Then the user should be redirected to the overview page

  # 3. Negative Path (Validation Error)
  Scenario: User leaves first name empty
    When the user enters "" as first name
    And the user enters "Doe" as last name
    And the user enters "12345" as postal code
    And the user clicks continue
    Then an error message "Error: First Name is required" should be displayed

  # 4. Edge/Alternative Flow (Partial Input)
  Scenario: User leaves postal code empty
    When the user enters "John" as first name
    And the user enters "Doe" as last name
    And the user enters "" as postal code
    And the user clicks continue
    Then an error message "Error: Postal Code is required" should be displayed