import yfinance as yf
import matplotlib.pyplot as plt
import numpy as np
import datetime

# --- Vortex Map Function ---
def vortex_map(a: float, b: int) -> int:
    s = str(int(a))
    digits = [int(d) for d in s]
    distributed = [b * d for d in digits]
    flat = [int(d) for x in distributed for d in str(x)]
    result = []
    carry = 0
    for d in flat:
        val = d + carry
        if val >= 10:
            carry = val // 10
            val %= 10
        else:
            carry = 0
        result.append(val)
    if carry:
        result.append(carry)
    return sum(result)

# --- Configuration ---
ticker = "TSLA"
multiplier = 9

# --- Put-Call Ratio Snapshots ---
sentiment_dates = {
    datetime.datetime(2025, 10, 23): 1.42,
    datetime.datetime(2025, 10, 24): 1.2141,
    datetime.datetime(2025, 9, 12): 0.6042
}

# --- Fetch Tesla closing prices for the relevant range ---
start_date = min(sentiment_dates.keys()) - datetime.timedelta(days=1)
end_date = max(sentiment_dates.keys()) + datetime.timedelta(days=1)

data = yf.download(ticker, start=start_date.strftime('%Y-%m-%d'),
                   end=end_date.strftime('%Y-%m-%d'), progress=False)
closes = data["Close"].dropna()
dates = closes.index.to_pydatetime()

# --- Match only the days we have sentiment for ---
matched_dates = []
matched_prices = []
matched_sentiment = []

for d, s in sentiment_dates.items():
    date_only = d.date()
    matching_idx = [i for i, x in enumerate(dates) if x.date() == date_only]
    if matching_idx:
        idx = matching_idx[0]
        matched_dates.append(d)
        matched_prices.append(closes.iloc[idx])
        matched_sentiment.append(s)

matched_prices = np.array(matched_prices)
matched_sentiment = np.array(matched_sentiment)

# --- Compute vortex values ---
vortex_vals = np.array([vortex_map(p, multiplier) for p in matched_prices], dtype=float)

# --- Normalize for plotting ---
prices_norm = (matched_prices - matched_prices.min()) / (matched_prices.max() - matched_prices.min())
vortex_norm = (vortex_vals - vortex_vals.min()) / (vortex_vals.max() - vortex_vals.min())
sentiment_norm = (matched_sentiment - matched_sentiment.min()) / (matched_sentiment.max() - matched_sentiment.min())

# --- Plot ---
plt.figure(figsize=(10, 7))
scatter = plt.scatter(prices_norm, vortex_norm, c=sentiment_norm, cmap='plasma', s=100, edgecolor='k')
plt.title("TSLA: Closing Price vs Vortex Value (Matched to Put-Call Ratio Days)", fontsize=14)
plt.xlabel("Normalized Closing Price")
plt.ylabel("Normalized Vortex Value")
cbar = plt.colorbar(scatter)
cbar.set_label("Put-Call Ratio (normalized)")
plt.grid(True, alpha=0.3)

# Annotate each point with the actual date
for i, d in enumerate(matched_dates):
    plt.text(prices_norm[i]+0.005, vortex_norm[i]+0.005, d.strftime('%m-%d'), fontsize=9)

plt.tight_layout()
plt.show()