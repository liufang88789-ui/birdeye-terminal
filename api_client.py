"""
Birdeye API Client — Free tier
Docs: https://docs.birdeye.so/docs/getting-started
"""
import os
import requests
import time

BASE_URL = "https://public-api.birdeye.so"

class BirdeyeClient:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.environ.get("BIRDEYE_API_KEY", "")
        self.headers = {"X-API-KEY": self.api_key} if self.api_key else {}
        self.rate_limit_delay = 0.3  # free tier: 10 req/sec

    def _get(self, path: str, params: dict = None, retry=3):
        for attempt in range(retry):
            try:
                resp = requests.get(f"{BASE_URL}{path}", headers=self.headers, params=params, timeout=15)
                if resp.status_code == 429:
                    time.sleep(2 ** attempt)
                    continue
                resp.raise_for_status()
                return resp.json().get("data", {})
            except Exception as e:
                if attempt == retry - 1:
                    raise
                time.sleep(1)
        return {}

    def get_token_price(self, address: str, network: str = "solana"):
        """Get current price for a token."""
        return self._get(f"/defi/price", {"address": address, "network": network})

    def get_token_metadata(self, address: str, network: str = "solana"):
        """Get token metadata."""
        return self._get(f"/defi/token_metadata", {"address": address, "network": network})

    def get_trending(self, network: str = "solana", category: str = "all", sort_by: str = "volume"):
        """Get trending tokens."""
        return self._get(f"/defi/trending", {
            "network": network,
            "category": category,
            "sort_by": sort_by,
            "sort_order": "desc"
        })

    def get_wallet_portfolio(self, address: str, network: str = "solana"):
        """Get wallet portfolio."""
        return self._get(f"/defi/wallet Portfolio", {"address": address, "network": network})

    def get_wallet_overview(self, address: str, network: str = "solana"):
        """Get wallet overview."""
        return self._get(f"/defi/wallet_overview", {"address": address, "network": network})

    def get_wallet_txns(self, address: str, network: str = "solana", limit: int = 10):
        """Get recent wallet transactions."""
        return self._get(f"/defi/wallet_txn", {
            "address": address,
            "network": network,
            "limit": limit
        })

    def get_token_history(self, address: str, network: str = "solana", address_type: str = "token", 
                          timeframe: str = "1D", **kwargs):
        """Get historical price data."""
        return self._get(f"/defi/history_price", {
            "address": address,
            "network": network,
            "address_type": address_type,
            "timeframe": timeframe,
            **kwargs
        })

    def get_top_tokens(self, network: str = "solana", sort_by: str = "volume", limit: int = 20):
        """Get top tokens by volume."""
        return self._get(f"/defi/market_activity", {
            "network": network,
            "sort_by": sort_by,
            "limit": limit
        })

    def search_token(self, query: str, networks: str = "solana"):
        """Search for a token."""
        return self._get(f"/defi/search", {"query": query, "networks": networks})
