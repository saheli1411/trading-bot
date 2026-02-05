import time
import hmac
import hashlib
import logging
import requests
from urllib.parse import urlencode

logger = logging.getLogger(__name__)

class BinanceFuturesClient:
    BASE_URL = "https://testnet.binancefuture.com"

    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret.encode()
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": api_key})

    def _sign_params(self, params: dict) -> dict:
        params["timestamp"] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret, query_string.encode(), hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def post(self, path: str, params: dict):
        signed_params = self._sign_params(params)
        url = self.BASE_URL + path

        logger.info(f"POST {url} | params={params}")

        response = self.session.post(url, params=signed_params, timeout=10)

        logger.info(f"Response [{response.status_code}]: {response.text}")

        response.raise_for_status()
        return response.json()
