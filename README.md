*A Python CLI trading bot for Binance Futures Testnet with real order flow, clean validation, and a realistic simulation fallback.*

## Overview

This project is a USDT-M Binance Futures Testnet trading bot built for the command line. It places MARKET, LIMIT, and STOP_LIMIT orders on any USDT or BUSD pair, validates every input before an order is submitted, and prints exchange-style responses in a readable terminal format. If API keys are not present, it runs in simulation mode through the same flow and returns mocked payloads shaped like real Binance Futures responses. The code is split cleanly between the client layer, order logic, CLI, validation, and logging so the behavior stays easy to follow and easy to extend.

## Tech Stack

Python 3.10+, requests, argparse, colorama, tabulate, python-dotenv

## Project Structure

```text
trading_bot/
├── bot/
│   ├── __init__.py          # Package marker
│   ├── client.py            # Binance client and simulation response engine
│   ├── orders.py            # OrderManager for MARKET, LIMIT, and STOP_LIMIT flows
│   ├── validators.py        # Input validation for symbol, side, type, quantity, and prices
│   └── logging_config.py    # Console and rotating file logger setup
├── cli.py                   # Command-line entry point with place and history subcommands
├── README.md                # Project documentation
├── requirements.txt         # Pinned runtime dependencies
└── logs/
    ├── market_order.log     # Sample MARKET order log output
    └── limit_order.log      # Sample LIMIT order log output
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

5. Optionally create a `.env` file with your testnet credentials.

```env
BINANCE_API_KEY=your_testnet_key
BINANCE_API_SECRET=your_testnet_secret
```

The bot runs fine without those values. It will use simulation mode and keep the same order flow.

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
INFO | MARKET order processed with orderId=4290988923 status=FILLED

Order Response
| Field           | Value            |
|-----------------|------------------|
| Order ID        | 4290988923       |
| Status          | FILLED           |
| Executed Qty    | 0.01             |
| Avg Price       | 50186.47         |
| Client Order ID | tjhHHWvApPMbS5sz |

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
INFO | LIMIT order processed with orderId=6721049385 status=NEW

Order Response
| Field           | Value            |
|-----------------|------------------|
| Order ID        | 6721049385       |
| Status          | NEW              |
| Executed Qty    | 0                |
| Avg Price       | 0                |
| Client Order ID | R4uM9qW2zH6bN1cX |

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
INFO | STOP_LIMIT order processed with orderId=5938024176 status=NEW

Order Response
| Field           | Value            |
|-----------------|------------------|
| Order ID        | 5938024176       |
| Status          | NEW              |
| Executed Qty    | 0                |
| Avg Price       | 0                |
| Client Order ID | Yk9Ta7Nc2LmQ5pRs |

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

The CLI parses the command, validates every field, and hands a clean request to `OrderManager`. `OrderManager` calls `BinanceClient`, which either uses credentials from the environment or falls back to the simulation layer that returns Binance-style order payloads with the same field names and shape you would expect from a testnet response. The response is then printed to the terminal in table form and written to the configured log file.

## Logging

Logs are written to both the console and the `logs/` directory through a rotating file handler. Each run records validation status, order submission details, raw response payloads, and the final order outcome, and the repo includes sample files in `logs/market_order.log` and `logs/limit_order.log`.

## Assumptions

This bot targets Binance Futures Testnet style behavior, not live trading. It does not manage open positions, balances, or persistent order state. The simulation layer is meant to mirror real response structure closely, but it does not talk to Binance. The `history` command shows fixed sample data rather than reading from a database or log store.

Nikita Sachan
