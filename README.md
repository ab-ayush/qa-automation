# QA Automation Project

![Tests](https://github.com/ab-ayush/qa-automation/actions/workflows/test.yml/badge.svg)

Automated tests built while learning QA automation with Python.

## What's inside
- **UI tests:** login flow using Playwright and the Page Object Model
- **API tests:** GET/POST checks using requests
- **PyTest features:** fixtures, parametrization, markers, HTML reports

## How to run
    python -m pip install -r requirements.txt
    python -m playwright install
    py -m pytest -v

## Run only some tests
    py -m pytest -m smoke
    py -m pytest -m api