# Birdeye Terminal — Bloomberg-Style CLI

**A real-time on-chain data terminal for Solana and EVM chains.**

Built for the [Birdeye Data Build in Public Competition Sprint 1](https://superteam.fun/earn/bounty/birdeye-data-4-week-bip-competition-sprint-1).

## What It Does

Birdeye Terminal brings Bloomberg-style data to the command line:

- **Token Lookup** — Real-time price, market cap, 24h volume, price history
- **Wallet Tracker** — Full portfolio, SOL balance, recent transactions
- **Trending Tokens** — Live trending tokens by category and network
- **Token Search** — Find any token by name or symbol across chains
- **Top Tokens** — Top tokens by trading volume
- **Price History** — Historical OHLCV data in multiple timeframes

## Supported Networks

- Solana (primary)
- Ethereum
- BSC
- Polygon
- And 10+ more EVM chains

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```bash
# Set API key (free at https://bds.birdeye.so)
export BIRDEYE_API_KEY=your_key_here

# Interactive terminal
python3 birdeye_terminal.py

# Individual commands
python3 birdeye_terminal.py trending solana
python3 birdeye_terminal.py wallet 7VqBdYyy9LG59Un6yzjAW8HPcTC4J63B9cZxBHWhhHsg
python3 birdeye_terminal.py token So11111111111111111111111111111111111111112
python3 birdeye_terminal.py search bitcoin
python3 birdeye_terminal.py top solana
python3 birdeye_terminal.py history So11111111111111111111111111111111111111112
```

## Example Output

```
╔══════════════════════════════════════════════╗
║    Birdeye Terminal — Bloomberg for Crypto   ║
║    Real-time on-chain data (Solana + EVM)   ║
╚══════════════════════════════════════════════╝

  Looking up token: So11111111111111111111111111111111111111112

  ──────────────────────────────────────────────────────
    TOKEN INFO
  ──────────────────────────────────────────────────────
    Wrapped SOL (SOL)

    Price: $142.53000000
    Market Cap: $64.22B
    24h Volume: $1.52B
    24h Change: +3.45%
```

## Get Your Free API Key

1. Visit [bds.birdeye.so](https://bds.birdeye.so)
2. Create a free account
3. Go to **Usages → Security**
4. Click **Generate Authentication Key**
5. Copy your API key

The free tier includes access to all major endpoints.

## Tech Stack

- Python 3.10+
- `requests` — HTTP client
- Birdeye Public API — On-chain data

## Submission

- **Competition**: Birdeye Data 4-Week BIP Competition — Sprint 1
- **Platform**: Superteam Earn
- **Prize**: $500 USDC + $500 Birdeye API credits

## License

MIT
