import xlsxwriter
import os.path

filename = "stock_data.xlsx"

def write_excel(ticker_data, valid_ticker):
    ticker_lookup = {item["ticker"]: item for item in ticker_data}
    dates = ticker_data[0]["date"]
    num_rows = len(dates)

    workbook = xlsxwriter.Workbook(filename)

    # Formats
    header_fmt  = workbook.add_format({'bold': True})
    date_fmt    = workbook.add_format({'num_format': 'yyyy-mm-dd'})
    money_fmt   = workbook.add_format({'num_format': '$#,##0.00'})
    pct_fmt     = workbook.add_format({'num_format': '0.00%'})

    # ── Sheet 1: raw_price ───────────────────────────────────────────
    ws = workbook.add_worksheet('raw_price')
    ws.set_column(0, 0, 20)
    ws.set_column(1, len(valid_ticker), 20)

    headers = ['date'] + valid_ticker
    for col, h in enumerate(headers):
        ws.write(0, col, h, header_fmt)

    for i, date in enumerate(dates):
        ws.write(i + 1, 0, date, date_fmt)
        for j, ticker in enumerate(valid_ticker):
            ws.write(i + 1, j + 1, ticker_lookup[ticker]['raw_price'][i], money_fmt)

    # ── Sheet 2: analytics ───────────────────────────────────────────
    ws2 = workbook.add_worksheet('analytics')
    ws2.set_column(0, 0, 20)
    ws2.set_column(1, len(valid_ticker) * 2, 20)

    headers2 = ['date'] + [f"{t}_daily_return" for t in valid_ticker] + [f"{t}_twenty_day" for t in valid_ticker]
    for col, h in enumerate(headers2):
        ws2.write(0, col, h, header_fmt)

    for i, date in enumerate(dates):
        ws2.write(i + 1, 0, date, date_fmt)
        for j, ticker in enumerate(valid_ticker):
            item = ticker_lookup[ticker]
            val = item['daily_return'][i] if i < len(item['daily_return']) else ''
            ws2.write(i + 1, j + 1, val, pct_fmt if val != '' else None)
        for j, ticker in enumerate(valid_ticker):
            item = ticker_lookup[ticker]
            idx = i - 19
            val = item['twenty_day_moving_average'][idx] if i >= 19 and idx < len(item['twenty_day_moving_average']) else ''
            ws2.write(i + 1, len(valid_ticker) + j + 1, val, pct_fmt if val != '' else None)

    # ── Sheet 3: analytics2 ──────────────────────────────────────────
    ws3 = workbook.add_worksheet('analytics2')
    ws3.set_column(0, 2, 20)

    for col, h in enumerate(['ticker', 'cumulative_return', 'volatility']):
        ws3.write(0, col, h, header_fmt)

    for i, ticker in enumerate(valid_ticker):
        item = ticker_lookup[ticker]
        ws3.write(i + 1, 0, ticker)
        ws3.write(i + 1, 1, item['cumulative_return'], pct_fmt)
        ws3.write(i + 1, 2, item['volatility'], pct_fmt)

    # ── Sheet 4: chart ───────────────────────────────────────────────
    ws4 = workbook.add_worksheet('chart')

    chart = workbook.add_chart({'type': 'line'})

    for j, ticker in enumerate(valid_ticker):
        chart.add_series({
            'name':       ticker,
            'categories': ['raw_price', 1, 0, num_rows, 0],
            'values':     ['raw_price', 1, j + 1, num_rows, j + 1],
        })

    chart.set_title({'name': 'Stock Price History'})
    chart.set_x_axis({'name': 'Date', 'date_axis': True})
    chart.set_y_axis({'name': 'Price (USD)'})
    chart.set_size({'width': 720, 'height': 450})
    chart.set_style(10)

    ws4.insert_chart('A1', chart)

    workbook.close()