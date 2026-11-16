import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt

money_invested = 100000                                                                                 #Try changing the money invested
pct_changes = (yf.download("AAPL", period="1y")["Close"].pct_change().dropna().squeeze()).tolist()      #Try any stock, like "AMZN", "MSFT" etc.
dollar_returns = [r * money_invested for r in pct_changes]
var_95 = np.percentile(dollar_returns, 5)                                                               #Experiment changing the percentile


plt.figure(figsize=(8, 5))
plt.hist(dollar_returns, bins=50, color="skyblue", edgecolor="black")
plt.axvline(var_95, color="red", linestyle="dashed", linewidth=2, label=f"95% VaR: ${var_95:,.2f}")
plt.title("AAPL Historical Simulation VaR (Last year)")                                                 #If you've changed the stock, change this too
plt.xlabel("Daily Profit / Loss ($)")
plt.ylabel("Frequency (Number of Days)")
plt.legend()
plt.grid(axis="y")
plt.show()