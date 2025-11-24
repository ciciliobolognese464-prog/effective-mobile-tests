# UI Auto-tests for effective-mobile.ru

This project contains automated UI tests for the effective-mobile.ru main page using Python 3.10, Playwright, Page Object pattern, and Allure reporting.

## Project Structure

```
effective-mobile-tests/
├── pages/
│   ├── __init__.py
│   ├── base_page.py          # Base Page class with common methods
│   └── main_page.py          # Main page Page Object with all locators
├── tests/
│   ├── __init__.py
│   └── test_main_page_navigation.py  # Navigation tests
├── conftest.py               # Pytest fixtures and Playwright configuration
├── requirements.txt          # Python dependencies
├── pytest.ini               # Pytest configuration
├── Dockerfile               # Docker configuration
└── README.md                # This file
```

## Features

- **Playwright**: Modern browser automation
- **Page Object Pattern**: Clean and maintainable test structure
- **Allure Reporting**: Detailed test reports with screenshots
- **Docker Support**: Easy containerized test execution
- **Parametrized Tests**: Efficient test coverage

## Local Setup and Running

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Installation

1. **Create a virtual environment** (recommended):

```bash
python -m venv venv
```

2. **Activate virtual environment**:

   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

3. **Install dependencies**:

```bash
pip install -r requirements.txt
```

4. **Install Playwright browsers**:

```bash
python -m playwright install --with-deps chromium
```

### Running Tests

#### Run all tests:

```bash
pytest
```

#### Run tests with Allure report:

```bash
# Generate Allure results
pytest --alluredir=allure-results

# View Allure report (requires Allure CLI)
allure serve allure-results
```

#### Run specific test file:

```bash
pytest tests/test_main_page_navigation.py
```

#### Run with HTML report:

```bash
pytest --html=report.html --self-contained-html
```

#### Run with verbose output:

```bash
pytest -v
```

## Docker Setup and Running

### Prerequisites

- Docker installed on your system

### Building Docker Image

```bash
docker build -t effective-mobile-tests .
```

### Running Tests in Docker

#### Basic run:

```bash
docker run --rm effective-mobile-tests
```

#### Run and get Allure results:

```bash
# Create directory for results on host
mkdir -p ./allure-results

# Run container and mount volume to get results
docker run --rm -v ${PWD}/allure-results:/app/allure-results effective-mobile-tests
```

On Windows PowerShell:
```powershell
# Create directory for results
New-Item -ItemType Directory -Force -Path .\allure-results

# Run container and mount volume
docker run --rm -v ${PWD}/allure-results:/app/allure-results effective-mobile-tests
```

On Windows CMD:
```cmd
mkdir allure-results
docker run --rm -v %CD%\allure-results:/app/allure-results effective-mobile-tests
```

### Viewing Allure Results from Docker

After running tests in Docker with volume mount, you can view the results:

```bash
allure serve allure-results
```

## Test Coverage

The tests cover:

- **Main page loading**: URL and title verification
- **Section visibility**: All main sections are visible on the page
- **Navigation**: Footer links navigate to correct sections
- **URL verification**: Hash/fragment verification after navigation
- **Element visibility**: Key elements are present and visible

### Navigation Tests

- About Us section navigation
- Contacts section navigation
- Vacancies section navigation
- Testimonials section navigation
- Services section visibility

## Allure Reports

Allure is used for detailed test reporting with:

- Test steps and descriptions
- Screenshots on failures
- Feature and story organization
- Test execution history

### Installing Allure CLI

To view Allure reports, you need Allure CLI:

**On Windows (using Scoop):**
```bash
scoop install allure
```

**On Linux/Mac:**
```bash
# Download from https://github.com/allure-framework/allure2/releases
# Or use package manager
```

**Using npm:**
```bash
npm install -g allure-commandline
```

## Configuration

### pytest.ini

Contains pytest configuration including:
- Test discovery patterns
- Markers for test categorization
- Default command-line options

### conftest.py

Contains:
- Playwright browser fixtures
- Page fixtures
- MainPage fixture
- Screenshot on failure hook

## Troubleshooting

### Playwright browsers not installed

If you get errors about missing browsers:

```bash
python -m playwright install --with-deps chromium
```

### Docker build fails

Make sure you have a stable internet connection and Docker has enough resources allocated.

### Allure results not generated

Ensure you're using the `--alluredir` flag:

```bash
pytest --alluredir=allure-results
```

## Notes

- Tests run in headless mode by default
- Screenshots are automatically attached to failed tests
- All tests include Allure steps and descriptions
- The project uses Playwright's sync API for simplicity

## License

This project is for testing purposes only.




