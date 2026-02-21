## Calculating the "intrinsic value(current price)" of "S&P500 - VOO and the Gold price (GLD)"
## Note: with helps on Gemini Ai but based with my own analysis
## Based on "Technical Analysis of the Financial Markets - John Murphy

import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

#downloading data the VOO and GLD in date: 2023-01-01
assets = ["VOO","GLD"]
for ticker in assets:
    data = yf.download(ticker, start = "2023-01-01")
        

    #Calculating the 'Intrinsic value' (Long-term Mean) vs Market Action
    # Info: According to Murphy , the MA200 identifies the Primary Trend (Major Market Cycle)
    data['MA200'] = data['Close'].rolling(window=200).mean()

    #Extracting latest values (using .item() for scalar conversion)
    current_price = data['Close'].iloc[-1].item()
    intrinsic_estimate = data['MA200'].iloc[-1].item()

    #Final Analysis Output
    print(f"--{ticker} Analysis--")
    print(f"Market price: ${current_price:.2f}")
    print(f"Intrinsic Value Estimate(MA200): ${intrinsic_estimate:.2f}")

    #Analysing if the current price is less or greater than 
    #intrinsic estimate for find if it's Undervalued or Overpriced

    if current_price < intrinsic_estimate:
        print("Status: Undervalued (Potential Opportunity)")
    else:
        print("Status: Overpriced (Strong Bullish Trend)")

    #Displays chart

    #Chart Figure Configuration
    plt.figure(figsize=(12,6))

    #Charting the data of Market price vs Intrinsic Value (Long-term Mean)
    plt.plot(data['Close'], label=f'Market Price {ticker}', color = 'blue', alpha=0.5)
    plt.plot(data['MA200'],label =f'Intrinsic Value {ticker} (MA200)', color='red', linewidth=2)
    plt.title(f"Murphy's Technical Analysis of {ticker}")
    plt.xlabel("Date")
    plt.ylabel("Price($)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()







