import pytest
from pathlib import Path

def pytest_addoption(parser):
    parser.addoption("--env", action="store", default=None, help="Env override (dev, qa, prod)")

def pytest_configure(config):
    env = config.getoption("--env")
    if env:
        # Only set if provided; default is picked by loader
        import os
        os.environ["ENVIRONMENT"] = env

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Example: capture artifacts on failure (extend for Playwright screenshots, HAR, etc.)
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        artifacts_dir = Path("artifacts") / item.nodeid.replace("::", "__").replace("/", "_")
        artifacts_dir.mkdir(parents=True, exist_ok=True)
        # Placeholder for screenshot or logs
        with open(artifacts_dir / "failure.txt", "w", encoding="utf-8") as f:
            f.write(str(rep.longrepr))
