# Question 2 – Google Search Selenium Bug Fix

## What was fixed
- Search locator changed from the invalid `q1` to Google's `q`.
- Typo `driver.titel` corrected to `driver.title`.
- Fixed sleep replaced by an explicit wait.
- Browser cleanup moved to `finally` with `driver.quit()`.
- Added a Page Object, logging, and automated-traffic challenge detection.

## Setup (PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Install Google Chrome, then run:
```powershell
python main.py
```

Selenium Manager (included with Selenium 4) normally resolves the matching ChromeDriver automatically. Google may occasionally show an automated-traffic challenge; the script logs that condition rather than claiming a successful search.
