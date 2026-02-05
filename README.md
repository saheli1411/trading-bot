I implemented a CLI-based Binance Futures Testnet trading bot with proper logging, validation, and error handling.
# Binance Futures Testnet Trading Bot

A simple Python CLI application to place orders on **Binance USDT-M Futures Testnet**.  
Built as part of a Python Developer application task.

---

## Features

- Place **MARKET** and **LIMIT** orders
- Supports **BUY** and **SELL**
- Binance Futures **Testnet (USDT-M)**
- CLI-based input using `argparse`
- Structured, reusable codebase
- API request/response logging
- Robust error handling

---

## Project Structure
trading_bot/
├── bot/
│ ├── client.py # Binance API client wrapper
│ ├── orders.py # Order placement logic
│ ├── validators.py # Input validation
│ └── logging_config.py
├── cli.py # CLI entry point
├── logs/
│ └── trading_bot.log # Sample logs (MARKET + LIMIT)
├── requirements.txt
└── README.md

## Setup Instructions

### 1. Clone repository

```bash
git clone <your-repo-url>
cd trading-bot
