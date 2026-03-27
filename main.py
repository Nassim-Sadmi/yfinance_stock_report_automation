import json
import fetcher
import excel_writer

def load_args_json(filename):
    with open(filename, 'r') as f:
        return json.load(f)

if __name__ == "__main__":
    arguments = load_args_json("config.json")
    tickers = arguments["tickers"]
    start_date = arguments["start_date"]
    end_date = arguments["end_date"]
    ticker_data, valid_ticker = fetcher.display_tickets_data(tickers, start_date, end_date)
    if valid_ticker:
        excel_writer.write_excel(ticker_data, valid_ticker)