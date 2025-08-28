import os
import yaml
from pydantic import BaseModel
from typing import Any, Dict

class WebSettings(BaseModel):
    base_url: str
    headless: bool = True
    browser: str = "chromium"
    slow_mo_ms: int = 0

class ApiSettings(BaseModel):
    base_url: str
    timeout_sec: int = 10

class MobileSettings(BaseModel):
    platformName: str
    deviceName: str
    appPackage: str
    appActivity: str
    automationName: str = "UiAutomator2"
    server_url: str = "http://127.0.0.1:4723"

class AwsSettings(BaseModel):
    region: str = "us-east-1"
    s3_bucket: str | None = None
    sns_topic_arn: str | None = None
    dynamodb_table: str | None = None
    use_secrets_manager: bool = False

class Settings(BaseModel):
    env: str
    web: WebSettings
    api: ApiSettings
    mobile: MobileSettings
    aws: AwsSettings

def load_yaml(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}

def load_settings() -> Settings:
    env = os.environ.get("ENVIRONMENT", "dev")
    path = os.path.join("config", "environments", f"{env}.yaml")
    raw = load_yaml(path)
    return Settings(env=env, **raw)
