import yfinance as yf
import logging
import analytics

logging.getLogger("yfinance").setLevel(logging.CRITICAL)

def display_tickets_data(tickers, start_date, end_date):
    valid_ticker = []
    invalid_ticker = []
    ticker_data = []
    historical_data = yf.download(tickers, start=start_date, end=end_date, group_by='ticker')
    if historical_data.empty:
        logging.error("ticker symbol not found or incorrect date range")
    else:
        for ticker in tickers:
            try:
                if historical_data[ticker].isna().all().all():
                    logging.warning(f"{ticker} stock values are undefined")
                    invalid_ticker.append(ticker)
                else:
                    ticker_close = historical_data[ticker]["Close"]
                    ticker_close_length = historical_data[ticker]["Close"].shape[0]
                    dates = ticker_close.index
                    daily_returns = analytics.daily_return(ticker_close, ticker_close_length)
                    cumulative_return = analytics.cumulative_return(ticker_close)
                    volatility = analytics.volatility(daily_returns)
                    twenty_day_moving_average = analytics.twenty_day_moving_average(ticker_close, ticker_close_length)
                    valid_ticker.append(ticker)
                    ticker_data.append({"date": dates, "ticker": ticker, "raw_price": ticker_close.values, "daily_return": daily_returns, "cumulative_return": cumulative_return, "volatility": volatility, "twenty_day_moving_average": twenty_day_moving_average})
            except Exception as e:
                logging.error(f"Unexpected error for {ticker}: {e}")
                invalid_ticker.append(ticker)
    return ticker_data, valid_ticker