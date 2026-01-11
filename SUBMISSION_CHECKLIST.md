# Activity 3 BDD - Submission Checklist

## ✅ Completed Requirements

### 1. Feature File (.feature) ✅

- **Location**: `features/checkout.feature`
- **Feature**: Checkout Information Validation
- **Scenarios**: 4 scenarios (2 happy path, 1 negative, 1 edge)
- **Structure**: Proper Given-When-Then format

### 2. Step Definitions (.py) ✅

- **Location**: `features/steps/checkout_steps.py`
- **Environment Setup**: `features/environment.py`
- All step definitions implemented with Playwright automation

### 3. Execution Evidence ✅

- **Console Output**: `test_execution_output.txt` (captured)
- **Results**:
  - 1 feature passed
  - 4 scenarios passed (100% pass rate)
  - 24 steps passed
  - Execution time: 25.979s

---

## ⚠️ To-Do for Complete Submission

### 4. Screenshot Evidence ❌

**Action Required**: Take screenshots showing:

- Browser automation in action (Playwright running tests)
- Test results from console
- SauceDemo checkout page during test execution

**How to capture**:

1. Run `behave` command
2. While browser is open, take screenshot
3. Or use Playwright's built-in screenshot capability

---

### 5. Recorded Issues and Improvements (Step 7) ❌

**Suggested Content for Activity File**:

#### Issues Found:

| Issue                           | Description                                                                                                                        |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| Empty string parameter matching | Initially, Behave couldn't match empty strings ("") in Gherkin scenarios, causing 2 scenarios to fail with "undefined" step errors |
| Missing dependencies            | Project lacked requirements.txt and installed packages, preventing test execution                                                  |
| Browser setup not reusable      | Initial implementation didn't properly isolate browser sessions between scenarios                                                  |

#### Improvements Made:

| Improvement                         | Description                                                                                                             |
| ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| Custom parse type for empty strings | Implemented `NullableString` custom type using regex pattern `.*` to handle empty string parameters in step definitions |
| Created requirements.txt            | Added dependency management file with behave==1.2.6 and playwright==1.48.0 for reproducible setup                       |
| Background step for test isolation  | Used Gherkin Background to ensure each scenario starts with a clean login state                                         |
| Proper cleanup in environment.py    | Implemented `before_scenario` and `after_scenario` hooks to manage browser lifecycle                                    |

---

### 6. Reflection (Step 8) ❌

**Suggested Content for Activity File**:

#### Reflection on BDD Experience:

**What I Learned**:

- The scenario that best represents user behavior is **"User leaves first name empty"** because it directly tests the validation logic that prevents incomplete form submissions, which is a common real-world user error.

- BDD focuses on **describing system behavior from the user's perspective** using plain language that stakeholders can understand, while TDD focuses on **testing implementation details** at the code level. BDD scenarios serve as both documentation and acceptance criteria.

- Non-technical stakeholders would understand these scenarios because they use **plain English with Given-When-Then structure** instead of technical jargon. For example, "Given the user is logged in" is clearer than "Given browser.navigate() and fill('#username')".

**Challenges Encountered**:

- Matching empty string parameters in Gherkin required custom parse types
- Understanding the difference between UI actions (click button) and user behavior (complete checkout)
- Balancing test isolation with execution speed (each scenario logs in fresh)

**Benefits of BDD**:

- Living documentation: The .feature file serves as both specification and test
- Clearer communication between developers and stakeholders
- Tests are more maintainable because business logic is separated from implementation
- Failures are easier to understand (scenario descriptions vs stack traces)

**Comparison with Traditional Testing**:

- Traditional unit tests verify "Did I build it right?" (code correctness)
- BDD tests verify "Did I build the right thing?" (feature correctness)
- BDD encourages thinking about user value before writing code

---

## 📝 Final Submission Checklist

Before submitting, ensure you have:

- [ ] ✅ `features/checkout.feature` - Feature file with 4 scenarios
- [ ] ✅ `features/steps/checkout_steps.py` - Step definitions
- [ ] ✅ `features/environment.py` - Test setup/teardown
- [ ] ✅ `test_execution_output.txt` - Console output evidence
- [ ] ❌ **Screenshots** of test execution (browser + results)
- [ ] ❌ **Completed Activity 3 file** with:
  - Issues found table filled
  - Improvements table filled
  - Reflection section completed
- [ ] ✅ `requirements.txt` - Dependencies documented
- [ ] ✅ Tests run successfully with `behave` command

---

## 🎯 Quality Checklist (Rubric Alignment)

| Criteria                          | Met? | Evidence                                                                            |
| --------------------------------- | ---- | ----------------------------------------------------------------------------------- |
| **BDD Scenario Quality**          | ✅   | Describes user behavior, not UI actions. Clear happy/negative/edge flows identified |
| **Step Definitions Implemented**  | ✅   | All steps mapped to Python with Playwright automation                               |
| **Assertions & Test Intent**      | ✅   | Clear assertions verify expected behavior (URL check, error message validation)     |
| **Test Execution**                | ✅   | All tests pass without errors. Evidence in test_execution_output.txt                |
| **Reflection & Learning Insight** | ⚠️   | **Needs completion** in activity file                                               |

---

## 💡 Quick Tips for Submission

1. **For Screenshots**: Run behave with `slow_mo=1000` in environment.py to give time for screenshots
2. **For Activity File**: Copy the suggested content above and customize with your own words
3. **Show Your Work**: Include both the original error messages and how you fixed them
4. **Be Specific**: Don't just say "it didn't work" - explain the empty string matching issue

---

## 📦 Files to Submit

```
Behavior-Driven-Development-BDD-in-Practice/
├── features/
│   ├── checkout.feature                      ✅ Submit this
│   ├── environment.py                        ✅ Submit this
│   └── steps/
│       └── checkout_steps.py                 ✅ Submit this
├── test_execution_output.txt                 ✅ Submit this
├── screenshots/                              ❌ Create and submit
│   ├── test_execution_browser.png
│   └── test_results_console.png
├── Activity 3 BDD with Behave and Playwright.md  ✅ Submit (with sections filled)
└── requirements.txt                          ✅ Submit this
```

**Good luck with your submission! 🚀**
