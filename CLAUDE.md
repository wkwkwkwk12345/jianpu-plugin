House rules
## My settings 
These are the lines to change for different market. 
Every prompt reads them from here. 
Bar size: daily A "day" in these rules means one bar, so with hourly bars the 200-day line is the 200-bar line. 
Data: from 2020-07-01 through 2026-10-23, from Yahoo Finance through the yfinance library, adjusted for splits and dividends. yfinance treats the end date as exclusive, so pass the day after. Training: 2022-01-03 to 2024-12-31. Locked test: 2025-01-02 to 2026-10-23 Study tickers: SPY QQQ IWM DIA XLK XLF XLE XLV XLI XLY XLP XLU XLB XLC XLRE TLT IEF SHY BIL GLD SLV USO DBC BTC-USD 
Market ticker: SPY. Its uptrend and downtrend days stand for the whole market. 
Engine candidates: SPY QQQ IWM DIA. Safe candidates: BIL SHY IEF TLT GLD Cash ticker: BIL. Idle money sits in it, and every safe candidate has to beat it. Studied but never traded: BTC-USD Sleeve tickers: every study ticker except the cash ticker and the ones never traded. Cost: 0.05% of the traded value on every buy and every sell. Starting money: $6500

## Data
Research data lives in data/prices.parquet and stops at the end date in my settings, so results never change. Reuse it and only download tickers it doesn't have yet. After every download, print the rows, first date, last date and any missing days for each ticker. If the bar size is shorter than a day, check how much history the source has at that size before using the dates, and tell me if it falls short. The live bot downloads the same kind of bars through the latest close into data/live_prices.parquet. It never writes to data/prices.parquet.

## Windows
A Every choice is made on the training window. The locked test runs once, after the choice is made, and nothing gets changed because of it. Data from before the training window only warms up the indicators

## Backtests
Signals use data up to and including that day's close. Every buy and every sell fills at the next day's open and pays the cost in my settings. Start with the starting money and mark equity at every close. Fractional shares are fine. Long only, no Leverage. Each window is its own run: start flat, act at the window's first open on the signal from the close before it, and value anything still open at the window's last close. A stop held at the broker fills at the stop price, or at the open if the day opens below it. Nothing gets tested until the backtester has passed its checks on fake data, which results/engine_check.json records. Every test reports total return, return per year, max drawdown, return per drawdown, trades, win rate, average win, average loss, profit factor, average days held and time in market. Results are judged on return per drawdown.

## What words mean
⁃ Bars per year: the number of bars in 252 trading days at my bar size, so 252 for daily bars.

config/system.yaml only changes when a prompt says to write it, when the kill check switches a sleeve off, or when I say yes No rule changes because of recent results. change goes back through the full test process first. Scheduled reviews can fix code. They never change rules. Every idea that gets tested is counted, including the ones that fail.
