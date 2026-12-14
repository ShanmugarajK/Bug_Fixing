# GenAI Prompt – Question 2: Selenium Bug Fixing

## Role
Act as a senior Python automation engineer and Selenium code reviewer.

## Task
Review the supplied Selenium script that opens Google, searches for `Python Selenium`, prints the page title, and closes the browser.

## Original code
```python
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.google.com")
search_box = driver.find_element(By.NAME, "q1")
search_box.send_keys("Python Selenium")
search_box.submit()
time.sleep(2)
print(driver.titel)
driver.close()
```

## Requirements
1. Identify every functional bug and explain its cause and likely runtime effect.
2. Correct the Google search locator and page-title access.
3. Replace fixed sleeps with explicit waits and meaningful expected conditions.
4. Ensure browser cleanup occurs even if an exception is raised.
5. Handle a Google automated-traffic challenge without pretending the search succeeded.
6. Generate complete, runnable Python code using Selenium 4.
7. Improve maintainability with functions or a small Page Object, logging, clear naming, and exception handling.
8. Include `requirements.txt` and exact Windows PowerShell execution instructions.
9. Do not invent successful test results. State any environment or live-site limitations.

## Expected output
- Bug-by-bug table: issue, why it occurs, correction.
- Complete corrected source code.
- Code-quality improvements and rationale.
- Installation and execution steps.
- A short verification checklist.

## Quality constraints
Use `By.NAME, "q"` for Google's search input and `driver.title` for the browser title. Prefer `driver.quit()` in a `finally` block so all browser windows and the session are terminated. Do not use arbitrary `time.sleep()` calls when an explicit wait is appropriate.
