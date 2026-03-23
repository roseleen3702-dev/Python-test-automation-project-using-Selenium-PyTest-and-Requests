# Python Test Automation Project

This project contains:

- A Selenium UI login test for [Sauce Demo](https://www.saucedemo.com/)
- An API test for [JSONPlaceholder](https://jsonplaceholder.typicode.com/)
- A clean modular structure using PyTest

## Project Structure

```text
.
|-- api_testing
|   |-- __init__.py
|   `-- test_api.py
|-- login_automation
|   |-- __init__.py
|   |-- driver_setup.py
|   |-- login_page.py
|   `-- test_login.py
|-- README.md
`-- requirements.txt
```

## Setup

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
pytest
```

## Notes

- The login test uses Selenium with Chrome in headless mode.
- Selenium Manager handles the ChromeDriver setup automatically.
- Make sure Google Chrome is installed on the machine where the test runs.
