# Binance Futures Testnet Trading Bot

## Overview

This project is a Python-based trading bot for Binance Futures Testnet (USDT-M).

Features:

- Market Orders
- Limit Orders
- BUY and SELL support
- CLI Interface
- Input Validation
- Logging
- Error Handling

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file:

```env
API_KEY=your_api_key
API_SECRET=your_api_secret
```

---

## Usage

Market Order:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Limit Order:

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

---

## Project Structure

trading_bot/

├── bot/

│ ├── client.py

│ ├── orders.py

│ ├── validators.py

│ └── logging_config.py

├── logs/

├── cli.py

├── requirements.txt

├── README.md

└── .env

---

## Assumptions

- Binance Futures Testnet account is configured.
- API credentials are valid.
- User has sufficient test balance.
