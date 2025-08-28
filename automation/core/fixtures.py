import os
import pytest
from typing import Iterator
from automation.core.container import build_container, Container
from automation.core.logger import setup_logger
from automation.core.drivers import web_page, mobile_driver
from automation.api.client import ApiClient
from automation.integrations.aws.secrets import get_secret_value
from automation.integrations.aws.ssm import get_param
from automation.integrations.aws.secrets import get_secret_value
from automation.integrations.aws.ssm import get_param

@pytest.fixture(scope="session")
def logger():
    return setup_logger()

@pytest.fixture(scope="session")
def container() -> Container:
    return build_container()

@pytest.fixture(scope="session")
def settings(container: Container):
    return container.settings

# ---- API client ----
@pytest.fixture(scope="session")
def api(settings):
    return ApiClient(base_url=settings.api.base_url, timeout=settings.api.timeout_sec)

# ---- Web (Playwright) ----
@pytest.fixture(scope="function")
def page(settings) -> Iterator:
    with web_page(settings.web) as p:
        yield p

# ---- Mobile (Appium) ----
@pytest.fixture(scope="function")
def mobile(settings) -> Iterator:
    with mobile_driver(settings.mobile) as d:
        yield d

@pytest.fixture(scope="session", autouse=True)
def _load_runtime_overrides(container, logger):
    """Optional: pull secure secrets/params at runtime without hardcoding."""
    s = container.settings
    if s.aws.use_secrets_manager:
        import os
        secret_id = os.getenv("API_TOKEN_SECRET_ID")  # e.g., /dev/api/token
        if secret_id:
            secret = get_secret_value(secret_id, region=s.aws.region)
            os.environ["API_TOKEN"] = secret.get("token", "")
    # Non-secret config override via SSM Parameter Store (example path)
    base_url_override = get_param(f"/{s.env}/web/base_url", region=s.aws.region)
    if base_url_override:
        s.web.base_url = base_url_override
