import numpy as np
import pandas as pd
import yfinance as yf

class Backtester:
    def __init__(self, df, initial_balance=10000):
        self.df = df.copy()
        self.initial_balance = initial_balance
        self.balance = initial_balance
        self.position = 0   # number of shares currently held
        self.trade_log = []

    def run(self, signals):
        """
        signals: pd.Series with +1 (buy), -1 (sell), 0 (hold)
        """
        for i in range(len(self.df)):
            price = self.df['Close'].iloc[i]
            signal = signals.iloc[i]

            # BUY signal
            if signal == 1 and self.position == 0:
                # buy as much as possible
                self.position = self.balance / price
                self.balance = 0
                self.trade_log.append((self.df.index[i], "BUY", price))

            # SELL signal
            elif signal == -1 and self.position > 0:
                # sell everything
                self.balance = self.position * price
                self.position = 0
                self.trade_log.append((self.df.index[i], "SELL", price))

        # Final portfolio value (if still holding shares)
        final_value = self.balance + self.position * self.df['Close'].iloc[-1]
        return final_value

    def results(self):
        profit = self.balance + self.position * self.df['Close'].iloc[-1] - self.initial_balance
        return {
            "Initial Balance": self.initial_balance,
            "Final Balance": self.balance + self.position * self.df['Close'].iloc[-1],
            "Profit": profit,
            "Return %": (profit / self.initial_balance) * 100,
            "Trades": self.trade_log
        }
