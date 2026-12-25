import pandas as pd
import ccxt

class OrderBookAnalyzer:
    """Gets the order book from an exchange and calculates some liquidity numbers."""

    def __init__(self, ticker: str, exchange_name: str = "binance"):
        # The ticker is the symbol we want, for example "BTC/USDT".
        self.ticker = ticker
        # This picks the exchange by its name, so we can change it later if we want.
        # `enableRateLimit` makes ccxt slow down the requests by itself.
        self.exchange = getattr(ccxt, exchange_name)({"enableRateLimit": True})

    def obtain_book_data(self, levels: int = 15) -> pd.DataFrame | None:
        """Take the top `levels` of bids and asks and put them in one DataFrame."""
        try:
            # Some exchanges don't like less than 20, so we always ask for at least 20.
            book = self.exchange.fetch_order_book(self.ticker, limit=max(levels, 20))

            # One little table for each side, then we keep only the levels we want.
            bids = pd.DataFrame(book["bids"][:levels], columns=["bid_price", "bid_qty"])
            asks = pd.DataFrame(book["asks"][:levels], columns=["ask_price", "ask_qty"])

            # Glue them side by side, so row 0 has the best bid and the best ask.
            df = pd.concat([bids, asks], axis=1)
            return df

        except Exception as e:
            # If the internet or the exchange fails, we show the error and return None.
            print(e)
            return None

    def get_spread(self, df: pd.DataFrame) -> float:
        """How far apart the best ask and the best bid are."""
        # The best bid is the biggest bid, and the best ask is the smallest ask.
        bid = df["bid_price"].max()
        ask = df["ask_price"].min()
        return ask - bid

    def get_mid_price(self, df: pd.DataFrame) -> float:
        """The price exactly in the middle of the best bid and the best ask."""
        best_bid = df["bid_price"].max()
        best_ask = df["ask_price"].min()
        return (best_bid + best_ask) / 2

    def get_market_depth(self, df: pd.DataFrame) -> float:
        """How much quantity is waiting on both sides of the book."""
        bid_quantity = df["bid_qty"].sum()
        ask_quantity = df["ask_qty"].sum()
        return bid_quantity + ask_quantity

    def get_order_imbalance(self, df: pd.DataFrame) -> float:
        """Shows if there is more buying or more selling, from -1 to 1.

        Bigger than 0 means more buyers, smaller than 0 means more sellers.
        """
        bid_depth = df["bid_qty"].sum()
        ask_depth = df["ask_qty"].sum()
        return (bid_depth - ask_depth) / (bid_depth + ask_depth)

    def get_weighted_mid_price(self, df: pd.DataFrame) -> float:
        """A mid price that cares about how much quantity is on each side."""
        best_ask = df["ask_price"].min()
        best_bid = df["bid_price"].max()
        # The total quantity on one side is the weight of the best price on the other side.
        bid_volume = df["bid_qty"].sum()
        ask_volume = df["ask_qty"].sum()
        return (best_ask * bid_volume + best_bid * ask_volume) / (bid_volume + ask_volume)


def view_results(ticker, spread, mid_price, market_depth, order_imbalance, wmp) -> None:
    """Print all the numbers in a nice and easy way."""
    print(f"{ticker.upper()} Analysis Results:")
    print(f"\nSpread: {spread:.2f}")
    print(f"Mid Price: {mid_price:.2f}USD")
    print(f"Market Depth: {market_depth:.2f}")
    print(f"Order Imbalance: {order_imbalance:.2f}")
    print(f"Weighted Mid Price: {wmp:.2f}USD")
