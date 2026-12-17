from database import Database
from ob_analyzer import OrderBookAnalyzer
from ob_analyzer import view_results


def main():
    """Get the book, calculate the numbers, show them and save them."""
    try:
        # Set up the database (it makes the table if it's missing).
        db = Database()
        ticker = "BTC/USDT"
        analyzer = OrderBookAnalyzer(ticker)
        book_data = analyzer.obtain_book_data()

        # If the book failed, we get None, so we don't want to use it.
        if book_data is not None:
            df = book_data
            # Ask the analyzer for every number we need.
            spread = analyzer.get_spread(df)
            mid_price = analyzer.get_mid_price(df)
            market_depth = analyzer.get_market_depth(df)
            order_imbalance = analyzer.get_order_imbalance(df)
            weigthed_mid_price = analyzer.get_weighted_mid_price(df)

            # Show the results and save one copy in the database.
            print(view_results(ticker, spread, mid_price, market_depth, order_imbalance, weigthed_mid_price))
            db.insert_data(ticker, spread, mid_price, market_depth, order_imbalance, weigthed_mid_price)

        else:
            # If something failed, just show it instead of doing nothing.
            error = book_data
            print(error)

    except Exception as e:
        # Catch any other problem so the program doesn't crash.
        print(e)


if __name__ == '__main__':
    main()
