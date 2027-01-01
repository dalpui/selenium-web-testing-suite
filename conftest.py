import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="all",
        choices=["chrome", "edge", "all"]
    )


def pytest_generate_tests(metafunc):
    if "driver" in metafunc.fixturenames:
        selected = metafunc.config.getoption("--browser")

        browsers = ["chrome", "edge"] if selected == "all" else [selected]

        metafunc.parametrize("driver", browsers, indirect=True)


@pytest.fixture
def driver(request):
    browser_name = request.param

    if browser_name == "chrome":
        options = ChromeOptions()
        options.add_argument("--headless")
        options.add_argument("--window-size=1920,1080")
        browser = webdriver.Chrome(options=options)

    elif browser_name == "edge":
        options = EdgeOptions()
        options.add_argument("--headless")
        options.add_argument("--window-size=1920,1080")
        browser = webdriver.Edge(options=options)

    try:
        yield browser
    finally:
        browser.quit()
