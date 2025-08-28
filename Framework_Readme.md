
# 🧪 Universal QA Automation Framework (Python) — Cloud-Native with AWS

A production-grade, **scalable** and **maintainable** automation framework supporting both **TDD (pytest)** and **BDD (pytest-bdd)** for:  
- **Web UI** testing via [Playwright](https://playwright.dev/python/)  
- **Mobile App** testing via [Appium](https://appium.io/)  
- **API** testing via [httpx](https://www.python-httpx.org/) + [Pydantic](https://docs.pydantic.dev/)  
- **AWS integrations** for artifacts, reporting, notifications, and orchestration.  

---

## 🔧 Prerequisites & Environment Setup

### 1. Install Python
- Download and install **Python 3.11+** from [python.org](https://www.python.org/downloads/).  
- Verify installation:
```bash
python --version
```

### 2. Install pip (Python package manager)
- Pip usually comes with Python. Verify:
```bash
pip --version
```
- If missing, install via:
```bash
python -m ensurepip --upgrade
```

### 3. Create & activate a Virtual Environment
```bash
# Create venv
python -m venv .venv

# Activate venv (Linux/Mac)
source .venv/bin/activate

# Activate venv (Windows)
.venv\Scripts\activate
```

### 4. Install dependencies
```bash
pip install -U pip
pip install -r requirements.txt
```

### 5. Install Playwright browsers
```bash
python -m playwright install
```

### 6. Appium Setup (for mobile)
```bash
npm install -g appium
appium driver install uiautomator2
```

### 7. AWS CLI (optional, for AWS integrations)
- Install AWS CLI: [Install Guide](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)  
- Verify:
```bash
aws --version
```
- Configure profile:
```bash
aws configure
```
(Provide access key, secret key, region. For CI/CD, use IAM OIDC roles instead of static keys.)

---

## 📂 Framework Structure

```
automation/
  core/          # Shared config, DI container, fixtures, hooks
  web/           # Page Objects (Playwright)
  mobile/        # Screen Objects (Appium)
  api/           # API client + Pydantic schemas
  flows/         # Business flows (combine multiple actions)
  integrations/  # AWS integrations (s3, sns, dynamodb, secrets, ssm)
tests/
  tdd/           # Traditional pytest tests (web/api/mobile)
  bdd/           # BDD scenarios (features + step definitions)
config/
  environments/  # YAML configs for dev/qa/prod
  secrets.yaml   # Local secrets (or pull from Secrets Manager)
lambda_smoke/    # Example Lambda handler for API health/smokes
.github/workflows/ci.yml  # CI/CD pipeline (GitHub Actions + AWS)
```

---

## ⚙️ Configuration

- Base configs in `config/environments/dev.yaml` (also qa.yaml, prod.yaml).  
- Override sensitive values via **Secrets Manager** or **SSM Parameter Store**.  
- Select env via:
```bash
export ENVIRONMENT=dev   # or qa / prod
```

---

## ▶️ Execution Commands

### 1. **Web Tests (Playwright)**
```bash
pytest -m "web" --headed -n auto --alluredir=allure-results
```
- `--headed` launches real browsers.  
- `-n auto` enables parallel tests.  
- Artifacts (screenshots/videos) saved in `artifacts/`.

### 2. **API Tests (httpx + Pydantic)**
```bash
pytest -m "api" -n auto --alluredir=allure-results
```
- Validates schemas with Pydantic.  
- Retries transient failures via `tenacity`.  

### 3. **Mobile Tests (Appium)**
```bash
pytest -m "mobile" --alluredir=allure-results
```
- Requires Appium server running locally or remote grid.  
- Device caps set in `config/environments/dev.yaml`.

### 4. **BDD Scenarios (pytest-bdd)**
```bash
pytest -m "bdd" -q --alluredir=allure-results
```
- `.feature` files live under `tests/bdd/features/`.  
- Step definitions in `tests/bdd/steps/`.

### 5. **Smoke Tests**
```bash
pytest -m "smoke" -q
```

---

## ☁️ AWS Integrations

- **S3:** Uploads test reports/artifacts (`artifacts/`, `allure-results/`) under `<env>/<run_id>/`.  
- **DynamoDB:** Stores run record (`run_id`, status, metadata).  
- **SNS:** Publishes pass/fail summary.  
- **Secrets Manager / SSM:** Supplies runtime secrets/config (API tokens, URLs).  
- **Lambda:** Example in `lambda_smoke/handler.py` for scheduled API smokes.  
- **Step Functions:** Orchestrate ECS test runs + notification flows.  

---

## 📦 Reports & Analytics

- **Allure Reports:**  
  ```bash
  allure serve allure-results
  ```  
- **S3-hosted reports:** Upload HTML to a static S3 bucket (optional).  
- **QuickSight dashboards:** Point Athena at DynamoDB/S3 summaries for SLA tracking.  

---

## 🔒 Security

- Use **OIDC IAM Roles** (no static AWS keys).  
- Restrict bucket/table/secret access per env (dev/qa/prod).  
- Enable encryption (SSE-KMS for S3/DynamoDB).  

---

## 🚀 CI/CD

- Out of the box **GitHub Actions** (`.github/workflows/ci.yml`).  
- Configures AWS via OIDC (`aws-actions/configure-aws-credentials`).  
- Parallel matrix for Web & API tests.  
- Publishes artifacts to GitHub and AWS.  

---

## 🧹 Developer Experience

- **Pre-commit hooks** with black/isort/flake8/mypy.  
- **Structlog + JSON logging**.  
- **Parallel execution** with `pytest-xdist`.  

---

### FAQ
- **Do I need AWS to run locally?** No. AWS calls are **no-ops** if you leave values empty.  
- **Where do I put real selectors?** In `automation/web/pages/*` and flows in `automation/flows/*`.  
- **How do I add more secrets?** Store in Secrets Manager; export the secret id via env (e.g., `FOO_SECRET_ID`) and read it in a fixture.  
