import sqlite3


class Database:
    """Small helper that saves our results in a SQLite file so we don't lose them."""

    def __init__(self, db_name: str = 'ob_analyzer.db'):
        # Remember the file name and create the table right away, so it always exists.
        self.db_name = db_name
        self.create_table()

    def create_table(self) -> None:
        """Create the table the first time we run the program (if it's not there yet)."""
        # `with` closes the connection for us when the block ends.
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            # `id` goes up by 1 each time, so every snapshot gets its own number.
            cursor.execute('''CREATE TABLE IF NOT EXISTS ob_analyzer_data (
            id                 INTEGER PRIMARY KEY AUTOINCREMENT,
            ticker             TEXT    NOT NULL,
            spread             REAL    NOT NULL,
            mid_price          REAL    NOT NULL,
            market_depth       REAL    NOT NULL,
            order_imbalance    REAL    NOT NULL,
            weighted_mid_price REAL    NOT NULL
            )''')

    def insert_data(self, ticker: str, spread: float, mid_price: float, market_depth: float, order_imbalance: float, wmp: float) -> sqlite3.Error| None:
        """Save one snapshot of the metrics.

        If something goes wrong, return the sqlite error; if it works, return None.
        """
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                # The `?` marks get filled with our values, so the values are safe.
                cursor.execute(
                            '''
                            INSERT INTO ob_analyzer_data
                            (ticker, spread, mid_price, market_depth, order_imbalance, weighted_mid_price)
                            VALUES (?, ?, ?, ?, ?, ?)
                            ''',
                        (ticker, spread, mid_price, market_depth, order_imbalance, wmp),
                        )
        except sqlite3.Error as e:
            return e

    def view_data(self) -> None:
        """Get all the saved rows so we can look at them later."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM ob_analyzer_data')
            # Take all the rows now, before the connection closes.
            return cursor.fetchall()
