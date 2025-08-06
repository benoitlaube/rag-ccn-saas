import httpx
import os
from loguru import logger
import json
import time
from typing import Optional, Dict

class LegifranceAPI:
    def __init__(self):
        self.client_id = os.getenv("LEGIFRANCE_CLIENT_ID")
        self.client_secret = os.getenv("LEGIFRANCE_CLIENT_SECRET")
        self.oauth_url = "https://oauth.piste.gouv.fr"
        self.api_base_url = "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app"
        self.access_token = None
        self.token_expiry = 0

    async def _get_access_token(self):
        if self.access_token and time.time() < self.token_expiry:
            return self.access_token

        token_url = f"{self.oauth_url}/api/oauth/token"
        headers = {
            "Content-Type": "application/x-www-form-urlencoded"
        }
        data = {
            "grant_type": "client_credentials",
            "client_id": self.client_id,
            "client_secret": self.client_secret
        }
        logger.info(f"Attempting to get OAuth token from {token_url}")
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(token_url, headers=headers, data=data)
                response.raise_for_status()
                token_data = response.json()
                self.access_token = token_data["access_token"]
                self.token_expiry = time.time() + token_data.get("expires_in", 3600) - 60 
                logger.info("OAuth token obtained successfully.")
                return self.access_token
        except httpx.HTTPStatusError as e:
            logger.error(f"HTTP error getting token: {e.response.status_code} - {e.response.text}")
            raise
        except Exception as e:
            logger.error(f"Error getting OAuth token: {e}")
            raise

    async def _make_api_request(self, method: str, endpoint: str, json_data: Optional[Dict] = None, params: Optional[Dict] = None):
        token = await self._get_access_token()
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
        url = f"{self.api_base_url}{endpoint}"
        logger.info(f"Making API request: {method} {url} with data: {json_data}")
        async with httpx.AsyncClient() as client:
            if method.upper() == "POST":
                response = await client.post(url, headers=headers, json=json_data, params=params)
            elif method.upper() == "GET":
                response = await client.get(url, headers=headers, params=params)
            else:
                raise ValueError("Unsupported HTTP method")
            response.raise_for_status()
            return response.json()

    async def list_conventions(self, page_number: int = 1, page_size: int = 10, idcc: Optional[str] = None, titre: Optional[str] = None) -> Dict:
        endpoint = "/list/conventions"
        request_body = {
            "pageNumber": page_number,
            "pageSize": page_size,
            "legalStatus": ["VIGUEUR"]
        }
        if idcc:
            request_body["idcc"] = idcc
        if titre:
            request_body["titre"] = titre
        return await self._make_api_request("POST", endpoint, json_data=request_body)

    async def get_kali_text(self, kali_id: str) -> Dict:
        endpoint = "/consult/kaliText"
        request_body = {
            "id": kali_id
        }
        return await self._make_api_request("POST", endpoint, json_data=request_body)

    async def search_ccn(self, query: str, page_number: int = 1, page_size: int = 10) -> Dict:
        endpoint = "/search"
        request_body = {
            "query": query,
            "pageNumber": page_number,
            "pageSize": page_size,
            "target": "KALI"
        }
        return await self._make_api_request("POST", endpoint, json_data=request_body)

legifrance_client = LegifranceAPI()
