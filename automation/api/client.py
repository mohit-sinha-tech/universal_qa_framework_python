import httpx
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from pydantic import BaseModel
from typing import Any, Dict

class ApiError(Exception):
    pass

class ApiClient:
    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url.rstrip('/')
        self.client = httpx.Client(timeout=timeout)

    def _url(self, path: str) -> str:
        path = path if path.startswith('/') else '/' + path
        return self.base_url + path

    @retry(
        retry=retry_if_exception_type(httpx.HTTPError),
        wait=wait_exponential(multiplier=0.5, min=1, max=8),
        stop=stop_after_attempt(3),
        reraise=True,
    )
    def get(self, path: str, **kwargs) -> httpx.Response:
        resp = self.client.get(self._url(path), **kwargs)
        return self._handle(resp)

    def post(self, path: str, json: Dict[str, Any] | None = None, **kwargs) -> httpx.Response:
        resp = self.client.post(self._url(path), json=json, **kwargs)
        return self._handle(resp)

    def _handle(self, resp: httpx.Response) -> httpx.Response:
        if resp.status_code >= 400:
            raise ApiError(f"{resp.status_code}: {resp.text}")
        return resp

    def close(self):
        self.client.close()

    def __del__(self):
        try:
            self.client.close()
        except Exception:
            pass
