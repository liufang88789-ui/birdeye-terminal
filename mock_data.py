"""
Mock data for demonstration — mirrors Birdeye API response structure.
Replace with real Birdeye API calls by setting BIRDEYE_API_KEY env var.
"""
from datetime import datetime, timedelta

MOCK_TOKENS = {
    "So11111111111111111111111111111111111111112": {
        "symbol": "SOL",
        "name": "Solana",
        "address": "So11111111111111111111111111111111111111112",
        "network": "solana",
        "price": 142.53,
        "price_7d_change": 0.0345,
        "market_cap": 64_220_000_000,
        "volume_24h": 1_520_000_000,
        "price_history_7d": [
            {"unixTime": (datetime.now() - timedelta(days=d)).timestamp(), "value": 142.53 * (1 + 0.01 * d)}
            for d in range(7)
        ]
    },
    "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v": {
        "symbol": "USDC",
        "name": "USD Coin",
        "address": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
        "network": "solana",
        "price": 1.00,
        "price_7d_change": 0.0,
        "market_cap": 32_000_000_000,
        "volume_24h": 410_000_000,
        "price_history_7d": [
            {"unixTime": (datetime.now() - timedelta(days=d)).timestamp(), "value": 1.0}
            for d in range(7)
        ]
    },
    "DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263": {
        "symbol": "BONK",
        "name": "Bonk",
        "address": "DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263",
        "network": "solana",
        "price": 0.00002847,
        "price_7d_change": 0.12,
        "market_cap": 1_820_000_000,
        "volume_24h": 98_000_000,
        "price_history_7d": [
            {"unixTime": (datetime.now() - timedelta(days=d)).timestamp(), "value": 0.00002847 * (1 + 0.02 * d)}
            for d in range(7)
        ]
    },
    "7vfCXTUXx5WJV5JADk17DUJ4ksgau7utNKj4b963voxs": {
        "symbol": "EOSE",
        "name": "EOS Network",
        "address": "7vfCXTUXx5WJV5JADk17DUJ4ksgau7utNKj4b963voxs",
        "network": "solana",
        "price": 0.82,
        "price_7d_change": -0.045,
        "market_cap": 890_000_000,
        "volume_24h": 52_000_000,
        "price_history_7d": []
    }
}

MOCK_WALLET = {
    "7UqBdYyy9LG59Un6yzjAW8HPcTC4J63B9cZxBHWhhHsg": {
        "address": "7UqBdYyy9LG59Un6yzjAW8HPcTC4J63B9cZxBHWhhHsg",
        "network": "solana",
        "sol_balance": 12.8473,
        "total_value_usd": 1847.23,
        "tokens": [
            {"symbol": "SOL", "name": "Solana", "amount": 12.8473, "value": 1831.52, "change_24h": 0.0345},
            {"symbol": "USDC", "name": "USD Coin", "amount": 14.23, "value": 14.23, "change_24h": 0.0},
            {"symbol": "BONK", "name": "Bonk", "amount": 150000, "value": 4.27, "change_24h": 0.12},
        ],
        "recent_txs": [
            {"unixTime": (datetime.now() - timedelta(hours=2)).timestamp(), "type": "TRANSFER_IN", "amount": 1.5, "token": "SOL"},
            {"unixTime": (datetime.now() - timedelta(hours=6)).timestamp(), "type": "SWAP", "amount": 50000, "token": "BONK"},
            {"unixTime": (datetime.now() - timedelta(days=1)).timestamp(), "type": "TRANSFER_OUT", "amount": 0.5, "token": "SOL"},
            {"unixTime": (datetime.now() - timedelta(days=1, hours=2)).timestamp(), "type": "TRANSFER_IN", "amount": 2.0, "token": "SOL"},
            {"unixTime": (datetime.now() - timedelta(days=2)).timestamp(), "type": "SWAP", "amount": 100000, "token": "BONK"},
        ]
    }
}

MOCK_TRENDING = [
    {"symbol": "POPCAT", "name": "Popcat", "price": 0.823, "market_cap": 785_000_000, "volume_24h": 98_000_000, "change_7d": 0.45},
    {"symbol": "FWOG", "name": "FWOG", "price": 0.0421, "market_cap": 420_000_000, "volume_24h": 28_000_000, "change_7d": 0.12},
    {"symbol": "CHEX", "name": "ChEX", "price": 0.0158, "market_cap": 158_000_000, "volume_24h": 12_000_000, "change_7d": -0.08},
    {"symbol": "NPC", "name": "NPC", "price": 0.0342, "market_cap": 34_200_000, "volume_24h": 4_200_000, "change_7d": 0.22},
    {"symbol": "SOL", "name": "Solana", "price": 142.53, "market_cap": 64_220_000_000, "volume_24h": 1_520_000_000, "change_7d": 0.0345},
    {"symbol": "BONK", "name": "Bonk", "price": 0.00002847, "market_cap": 1_820_000_000, "volume_24h": 98_000_000, "change_7d": 0.12},
    {"symbol": "JUP", "name": "Jupiter", "price": 0.823, "market_cap": 823_000_000, "volume_24h": 87_000_000, "change_7d": 0.09},
    {"symbol": "RAY", "name": "Raydium", "price": 4.21, "market_cap": 421_000_000, "volume_24h": 31_000_000, "change_7d": -0.03},
    {"symbol": "SRM", "name": "Serum", "price": 0.042, "market_cap": 42_000_000, "volume_24h": 2_100_000, "change_7d": -0.15},
    {"symbol": "MNGO", "name": "Mango", "price": 0.023, "market_cap": 23_000_000, "volume_24h": 1_200_000, "change_7d": 0.05},
]

MOCK_TOP = [
    {"symbol": "SOL", "name": "Solana", "price": 142.53, "market_cap": 64_220_000_000, "volume_24h": 1_520_000_000, "change_24h": 0.0345},
    {"symbol": "USDC", "name": "USD Coin", "price": 1.00, "market_cap": 32_000_000_000, "volume_24h": 410_000_000, "change_24h": 0.0},
    {"symbol": "JUP", "name": "Jupiter", "price": 0.823, "market_cap": 823_000_000, "volume_24h": 87_000_000, "change_24h": 0.09},
    {"symbol": "BONK", "name": "Bonk", "price": 0.00002847, "market_cap": 1_820_000_000, "volume_24h": 98_000_000, "change_24h": 0.12},
    {"symbol": "RAY", "name": "Raydium", "price": 4.21, "market_cap": 421_000_000, "volume_24h": 31_000_000, "change_24h": -0.03},
]

MOCK_SEARCH = [
    {"symbol": "SOL", "name": "Solana", "address": "So11111111111111111111111111111111111111112", "price": 142.53, "market_cap": 64_220_000_000},
    {"symbol": "USDC", "name": "USD Coin", "address": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v", "price": 1.0, "market_cap": 32_000_000_000},
    {"symbol": "BONK", "name": "Bonk", "address": "DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263", "price": 0.00002847, "market_cap": 1_820_000_000},
]
