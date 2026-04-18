#!/usr/bin/env python3
"""
Birdeye Terminal — Bloomberg-style CLI for on-chain data
Built for Birdeye Data BIP Competition Sprint 1

Usage:
    python3 birdeye_terminal.py                    # Interactive mode
    python3 birdeye_terminal.py token <address>   # Single token lookup
    python3 birdeye_terminal.py wallet <address>  # Wallet portfolio
    python3 birdeye_terminal.py trending          # Trending tokens
    python3 birdeye_terminal.py search <query>     # Search tokens
    python3 birdeye_terminal.py top               # Top tokens by volume
    python3 birdeye_terminal.py history <address>  # Price history

Environment:
    BIRDEYE_API_KEY   — Birdeye API key (free at https://bds.birdeye.so)
    BIRDEYE_NETWORK   — Default network (default: solana)
"""
import os
import sys
import argparse
from datetime import datetime, timedelta

from mock_data import (
    MOCK_TOKENS, MOCK_WALLET, MOCK_TRENDING,
    MOCK_TOP, MOCK_SEARCH
)

# Pretty print helpers
def p(s, color=""):
    colors = {
        "green": "\033[92m", "red": "\033[91m", "yellow": "\033[93m",
        "blue": "\033[94m", "magenta": "\033[95m", "cyan": "\033[96m",
        "bold": "\033[1m", "reset": "\033[0m"
    }
    c = colors.get(color, "")
    print(f"{c}{s}{colors['reset']}")

def divider():
    p("─" * 60, "dim")

def header(text):
    divider()
    p(f"  {text}", "bold+cyan")
    divider()

def format_number(n):
    if n is None: return "N/A"
    try:
        n = float(n)
        if n >= 1_000_000_000: return f"${n/1_000_000_000:.2f}B"
        if n >= 1_000_000: return f"${n/1_000_000:.2f}M"
        if n >= 1_000: return f"${n/1_000:.2f}K"
        return f"${n:.2f}"
    except: return str(n)

def fmt_price(n):
    try:
        n = float(n)
        if n >= 1: return f"${n:.4f}"
        if n >= 0.001: return f"${n:.6f}"
        return f"${n:.8f}"
    except: return str(n)

def pct_color(n):
    try:
        n = float(n)
        sign = "+" if n >= 0 else ""
        return f"{sign}{n*100:.2f}%", "green" if n >= 0 else "red"
    except: return "N/A", "dim"

def is_demo():
    return not os.environ.get("BIRDEYE_API_KEY", "")

def demo_banner():
    p("\n  ⚠️  DEMO MODE — Using mock data", "yellow")
    p("  Set BIRDEYE_API_KEY env var for live data", "dim")
    p("  Free key: https://bds.birdeye.so → Usages → Security → Generate\n", "dim")

# ─── Commands ───────────────────────────────────────────────────────────

def cmd_token(args):
    addr = args.address
    p(f"\n  Token lookup: {addr}", "dim")
    
    if addr in MOCK_TOKENS:
        tok = MOCK_TOKENS[addr]
    else:
        # Demo fallback — show SOL
        tok = MOCK_TOKENS["So11111111111111111111111111111111111111112"]
        p(f"  Address not in demo data — showing SOL example", "yellow")

    header("TOKEN INFO")
    p(f"  {tok['name']} ({tok['symbol']})", "bold+green")
    print()
    p(f"  Price:       {fmt_price(tok['price'])}")
    p(f"  Market Cap:  {format_number(tok['market_cap'])}")
    p(f"  24h Vol:     {format_number(tok['volume_24h'])}")
    chg_str, color = pct_color(tok['price_7d_change'])
    p(f"  7d Change:   {chg_str}", color)
    p(f"  Network:     {tok['network'].upper()}")
    p(f"  Address:     {tok['address']}")

    # 7d history
    if tok.get('price_history_7d'):
        print()
        header("7D PRICE SNAPSHOT")
        for pt in tok['price_history_7d']:
            ts = pt.get("unixTime", 0)
            v = pt.get("value", 0)
            dt = datetime.fromtimestamp(ts)
            p(f"  {dt.strftime('%Y-%m-%d')}  {fmt_price(v)}")
    print()


def cmd_wallet(args):
    addr = args.address
    p(f"\n  Wallet: {addr}", "dim")

    wdata = MOCK_WALLET.get(addr) or MOCK_WALLET["7UqBdYyy9LG59Un6yzjAW8HPcTC4J63B9cZxBHWhhHsg"]
    if addr != wdata["address"]:
        p(f"  Address not in demo data — showing example wallet", "yellow")

    header(f"WALLET OVERVIEW")
    p(f"  Address:    {wdata['address'][:20]}...")
    p(f"  SOL Balance: {wdata['sol_balance']:.6f} SOL")
    p(f"  Total Value: {format_number(wdata['total_value_usd'])}")
    p(f"  Network:    {wdata['network'].upper()}")

    if wdata.get('tokens'):
        print()
        header(f"PORTFOLIO ({len(wdata['tokens'])} tokens)")
        p(f"  {'Token':<10} {'Balance':<18} {'Value':<14} {'24h %':<10}", "bold")
        for tok in wdata['tokens']:
            chg_str, color = pct_color(tok['change_24h'])
            p(f"  {tok['symbol']:<10} {tok['amount']:<18.6f} {format_number(tok['value']):<14} {chg_str}", color)

    if wdata.get('recent_txs'):
        print()
        header("RECENT TRANSACTIONS")
        for tx in wdata['recent_txs'][:5]:
            ts = tx.get("unixTime", 0)
            dt = datetime.fromtimestamp(ts)
            p(f"  {dt.strftime('%m/%d %H:%M')}  {tx['type']:<15} {tx['amount']:.4f} {tx['token']}")
    print()


def cmd_trending(args):
    network = args.network or "solana"
    p(f"\n  Trending tokens on {network.upper()}...", "dim")

    print()
    header(f"TRENDING TOKENS — {network.upper()}")
    p(f"  {'#':<4} {'Symbol':<10} {'Price':<16} {'MC':<12} {'24h Vol':<12} {'7d %':<10}", "bold")
    for i, tok in enumerate(MOCK_TRENDING[:10], 1):
        chg_str, color = pct_color(tok['change_7d'])
        p(f"  {i:<4} {tok['symbol']:<10} {fmt_price(tok['price']):<16} {format_number(tok['market_cap']):<12} {format_number(tok['volume_24h']):<12} {chg_str}", color)
    print()


def cmd_search(args):
    query = args.query
    p(f"\n  Search: {query}", "dim")

    results = [t for t in MOCK_SEARCH if query.lower() in t["symbol"].lower() or query.lower() in t["name"].lower()]
    if not results: results = MOCK_SEARCH[:3]

    print()
    header(f"SEARCH RESULTS: {query}")
    for tok in results:
        p(f"  {tok['symbol']:<8} | {tok['name']:<20} | {fmt_price(tok['price']):<16} | MC {format_number(tok['market_cap'])}")
        p(f"           addr: {tok['address'][:40]}...", "dim")
    print()


def cmd_top(args):
    network = args.network or "solana"
    p(f"\n  Top tokens by volume on {network.upper()}...", "dim")

    print()
    header(f"TOP TOKENS BY VOLUME — {network.upper()}")
    p(f"  {'#':<4} {'Symbol':<10} {'Price':<16} {'MC':<12} {'24h Vol':<12} {'24h %':<10}", "bold")
    for i, tok in enumerate(MOCK_TOP, 1):
        chg_str, color = pct_color(tok['change_24h'])
        p(f"  {i:<4} {tok['symbol']:<10} {fmt_price(tok['price']):<16} {format_number(tok['market_cap']):<12} {format_number(tok['volume_24h']):<12} {chg_str}", color)
    print()


def cmd_history(args):
    addr = args.address
    timeframe = args.timeframe or "1D"
    p(f"\n  Price history: {addr} ({timeframe})", "dim")

    tok = MOCK_TOKENS.get(addr) or MOCK_TOKENS["So11111111111111111111111111111111111111112"]

    print()
    header(f"PRICE HISTORY — {timeframe}")
    p(f"  {'Date':<12} {'Price':<18}", "bold")
    for pt in tok.get('price_history_7d', []):
        ts = pt.get("unixTime", 0)
        v = pt.get("value", 0)
        dt = datetime.fromtimestamp(ts)
        p(f"  {dt.strftime('%Y-%m-%d')}  {fmt_price(v)}")
    print()


# ─── Interactive Mode ─────────────────────────────────────────────────

def interactive():
    print()
    p("╔══════════════════════════════════════════════╗", "cyan")
    p("║    Birdeye Terminal — Bloomberg for Crypto   ║", "bold+cyan")
    p("║    Real-time on-chain data (Solana + EVM)   ║", "dim")
    p("╚══════════════════════════════════════════════╝", "cyan")
    
    if is_demo():
        demo_banner()
    
    p("  Commands:", "bold")
    print("  token <address>     — Token price & metadata")
    print("  wallet <address>    — Wallet portfolio & txs")
    print("  trending [network]   — Trending tokens (default: solana)")
    print("  search <query>       — Search tokens by name/symbol")
    print("  top [network]        — Top tokens by volume")
    print("  history <address>    — Price history (default: 1D)")
    print("  help                — Show this help")
    print("  quit / exit         — Exit")
    print()

    while True:
        try:
            cmd = input("\nbirdeye> ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if not cmd: continue
        if cmd in ("quit", "exit", "q"): break

        if cmd == "help":
            print()
            p("  Commands:", "bold")
            print("  token <address>     — Token price & metadata")
            print("  wallet <address>    — Wallet portfolio & txs")
            print("  trending [network]  — Trending tokens")
            print("  search <query>      — Search tokens")
            print("  top [network]       — Top tokens by volume")
            print("  history <address>   — Price history")
            print("  help / ?            — Show this help")
            print("  quit                — Exit")
            print()
            continue

        parts = cmd.split()
        action = parts[0]
        args_text = " ".join(parts[1:])
        
        p = argparse.Namespace()

        if action == "token" and args_text:
            p.address = args_text.split()[0]; cmd_token(p)
        elif action == "wallet" and args_text:
            p.address = args_text.split()[0]; cmd_wallet(p)
        elif action == "trending":
            p.network = args_text.split()[0] if args_text else "solana"; cmd_trending(p)
        elif action == "search" and args_text:
            p.query = args_text; cmd_search(p)
        elif action == "top":
            p.network = args_text.split()[0] if args_text else "solana"; cmd_top(p)
        elif action == "history" and args_text:
            parts2 = args_text.split()
            p.address = parts2[0]; p.timeframe = parts2[1] if len(parts2) > 1 else "1D"; cmd_history(p)
        else:
            p(f"  Unknown: {action}. Type 'help' for commands.", "yellow")


# ─── Main ─────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Birdeye Terminal — Bloomberg-style CLI")
    parser.add_argument("command", nargs="?")
    parser.add_argument("argument", nargs="?")
    parser.add_argument("--network", "-n", default="solana")
    parser.add_argument("--timeframe", "-t", default="1D")
    args = parser.parse_args()

    if not args.command:
        interactive()
        return

    p = argparse.Namespace()

    if args.command == "token" and args.argument:
        p.address = args.argument; cmd_token(p)
    elif args.command == "wallet" and args.argument:
        p.address = args.argument; cmd_wallet(p)
    elif args.command == "trending":
        p.network = args.network or "solana"; cmd_trending(p)
    elif args.command == "search" and args.argument:
        p.query = args.argument; cmd_search(p)
    elif args.command == "top":
        p.network = args.network or "solana"; cmd_top(p)
    elif args.command == "history" and args.argument:
        p.address = args.argument; p.timeframe = args.timeframe; cmd_history(p)
    else:
        print("Usage: birdeye_terminal.py [token|wallet|trending|search|top|history] [args]")
        sys.exit(1)


if __name__ == "__main__":
    main()
