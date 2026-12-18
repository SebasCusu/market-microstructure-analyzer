# Market Microstructure Analyzer

A Python tool for analyzing financial market microstructure using real-time market data and order book information.

The project focuses on understanding market liquidity, bid-ask spreads, market depth, and order book imbalance using Python, Pandas, and CCXT.

## Features

- **Order Book Analysis:** Retrieve and analyze market order book data.
- **Bid-Ask Spread:** Calculate the difference between the best bid and ask prices.
- **Market Depth:** Analyze liquidity across multiple price levels.
- **Order Book Imbalance:** Measure the difference between buy-side and sell-side liquidity.
- **Market Data:** Retrieve order book data from supported cryptocurrency exchanges using CCXT.
- **Data Analysis:** Process and analyze market data using Pandas.

## Technologies

- Python
- Pandas
- CCXT
- SQlite

## Purpose

The goal of this project is to explore how financial markets work at a microstructure level.

Instead of focusing on price charts alone, it analyzes the structure of the order book to understand liquidity, supply and demand, and the relationship between bid and ask orders.

## Example Metrics

- Bid Price
- Ask Price
- Bid-Ask Spread
- Mid Price
- Market Depth
- Order Book Imbalance

## Installation

Clone the repository:

```bash
git clone https://github.com/SebasCusu/market-microstructure-analyzer.git
cd market-microstructure-analyzer
```

Install the dependencies:

```bash
pip install pandas ccxt 
```

## Usage

Run the analyzer:

```bash
python main.py
```


## Author

Developed by SebasCusu.

A personal project exploring Python, quantitative finance, and market microstructure.
Jesus loves u (:
