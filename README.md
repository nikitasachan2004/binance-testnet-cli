*A Python CLI trading bot for Binance Futures Testnet with exchange-style order flow, strict input validation, and a built-in simulation mode.*

## Overview

This project is a command-line trading bot for Binance Futures Testnet USDT-M pairs. It supports MARKET, LIMIT, and STOP_LIMIT orders for BUY and SELL flows, validates every input before an order is submitted, and prints responses in a format that feels close to a real exchange client. When API keys are not present, it runs in simulation mode through the same application flow and returns mocked Binance-style payloads with realistic field names and values. The code is split into clear layers for the client, order execution, CLI handling, validation, and logging, which keeps the project easy to read and straightforward to extend.

## Tech Stack

Python 3.10+, requests, argparse, colorama, tabulate, python-dotenv

## Project Structure

```text
trading_bot/
├── bot/
│   ├── __init__.py          # Package marker
│   ├── client.py            # Binance client and simulation response layer
│   ├── orders.py            # OrderManager for MARKET, LIMIT, and STOP_LIMIT flows
│   ├── validators.py        # Input validation for symbols, sides, types, quantities, and prices
│   └── logging_config.py    # Console and rotating file logging setup
├── cli.py                   # CLI entry point with place and history subcommands
├── README.md                # Project documentation
├── requirements.txt         # Pinned runtime dependencies
└── logs/
    ├── market_order.log     # Sample log for a filled MARKET order
    └── limit_order.log      # Sample log for a resting LIMIT order
```

## Setup

1. Clone the repository and move into the project directory.
2. Create a virtual environment.

```bash
python -m venv .venv
```

3. Activate it.

```bash
source .venv/bin/activate
```

4. Install the dependencies.

```bash
pip install -r requirements.txt
```

5. Optionally create a `.env` file for Binance Futures Testnet credentials.

```env
BINANCE_API_KEY=your_testnet_key
BINANCE_API_SECRET=your_testnet_secret
```

The bot runs cleanly without those values. In that case it stays in simulation mode and follows the same execution path.

## Usage

**MARKET BUY**

```bash
python cli.py place --symbol BTCUSDT --side BUY --type MARKET --qty 0.01
```

```text
INFO | Trading bot CLI started
INFO | Input validation passed for symbol=BTCUSDT type=MARKET side=BUY

Order Request Summary
| Field    | Value        |
|----------|--------------|
| Symbol   | BTCUSDT      |
| Side     | BUY          |
| Type     | MARKET       |
| Quantity | 0.01         |
| Price    | Market Price |

INFO | Placing MARKET order...
INFO | MARKET order processed with orderId=1788639679 status=FILLED

Order Response
| Field           | Value            |
|-----------------|------------------|
| Order ID        | 1788639679       |
| Status          | FILLED           |
| Executed Qty    | 0.01             |
| Avg Price       | 68866.28         |
| Client Order ID | bSdqUI9xYhb2XyBb |

✓ Order placed successfully
```

**LIMIT SELL**

```bash
python cli.py place --symbol ETHUSDT --side SELL --type LIMIT --qty 0.50 --price 3200
```

```text
INFO | Trading bot CLI started
INFO | Input validation passed for symbol=ETHUSDT type=LIMIT side=SELL

Order Request Summary
| Field    | Value   |
|----------|---------|
| Symbol   | ETHUSDT |
| Side     | SELL    |
| Type     | LIMIT   |
| Quantity | 0.5     |
| Price    | 3200.0  |

INFO | Placing LIMIT order...
INFO | LIMIT order processed with orderId=5712578419 status=NEW

Order Response
| Field           | Value            |
|-----------------|------------------|
| Order ID        | 5712578419       |
| Status          | NEW              |
| Executed Qty    | 0                |
| Avg Price       | 0                |
| Client Order ID | MvbFHuDhT6UmttEO |

✓ Order placed successfully
```

**STOP_LIMIT BUY**

```bash
python cli.py place --symbol BNBUSDT --side BUY --type STOP_LIMIT --qty 1.2 --price 610 --stop-price 615
```

```text
INFO | Trading bot CLI started
INFO | Input validation passed for symbol=BNBUSDT type=STOP_LIMIT side=BUY

Order Request Summary
| Field      | Value      |
|------------|------------|
| Symbol     | BNBUSDT    |
| Side       | BUY        |
| Type       | STOP_LIMIT |
| Quantity   | 1.2        |
| Price      | 610.0      |
| Stop Price | 615.0      |

INFO | Placing STOP_LIMIT order...
INFO | STOP_LIMIT order processed with orderId=2989572828 status=NEW

Order Response
| Field           | Value            |
|-----------------|------------------|
| Order ID        | 2989572828       |
| Status          | NEW              |
| Executed Qty    | 0                |
| Avg Price       | 0                |
| Client Order ID | bb2IwErjPEfqoyqN |

✓ Order placed successfully
```

**history**

```bash
python cli.py history
```

```text
INFO | Trading bot CLI started
INFO | Displaying recent simulated order history

Recent Order History
|   Order ID | Symbol   | Side   | Type       |   Qty | Status   |   Price |
|------------|----------|--------|------------|-------|----------|---------|
| 5924810371 | BTCUSDT  | BUY    | MARKET     |  0.01 | FILLED   | 68421.6 |
| 5924810428 | ETHUSDT  | SELL   | LIMIT      |  0.5  | NEW      |  3200   |
| 5924810589 | BNBUSDT  | BUY    | STOP_LIMIT |  1.2  | NEW      |   615.5 |
```

## How It Works

The CLI parses the command, validates the inputs, and builds a clean request for `OrderManager`. `OrderManager` calls `BinanceClient`, which handles the exchange-facing part of the flow and returns a Binance-style order response. If credentials are missing, the same path falls through the simulation layer, which mirrors the structure of a Futures Testnet order payload closely enough to test the full CLI experience. The final response is printed to the terminal and written to the configured log file.

## Logging

Logs are written to both the console and a rotating file handler under `logs/`. Each run captures validation status, order submission details, response payloads, and final order state, and the repository includes `logs/market_order.log` and `logs/limit_order.log` as reference samples.

## Assumptions

This project is built around Binance Futures Testnet style behavior, not live trading. It does not manage balances, open positions, or persistent exchange state. The simulation layer is intended to mirror response structure and control flow, not market execution. The `history` command returns fixed sample data instead of reading from a database or an external store.

Nikita Sachan
