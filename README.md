# SauceDemo Purchase Automation (Practice Project)

Automated UI test practice script for the purchase flow using Python and pytest, along with generated HTML test reports (reports/).

## Tech Stack
- Language: Python
- Test Runner: pytest
- Reporting: HTML report (pytest-html)

## Project Structure
- test_purchase.py - Purchase flow test script
- conftest.py - pytest fixtures and configuration
- reports/ - Generated HTML test reports

## How to Run Tests
1. Install dependencies:
pip install pytest pytest-html

2. Run tests:
pytest --html=reports/report.html
