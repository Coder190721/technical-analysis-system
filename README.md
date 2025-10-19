# Technical Analysis System

A comprehensive technical analysis tool for stocks and commodities with Japanese candlestick pattern recognition, trend analysis, and MACD confirmation.

## 🎯 Features

- **Japanese Candlestick Patterns**: 15+ pattern recognition
- **Trend Analysis**: Support/resistance levels and trendlines
- **MACD Analysis**: Momentum confirmation and signals
- **Multi-Market Support**: USA, UK, EU, India markets
- **Interactive Charts**: Professional HTML visualizations
- **Rate Limiting**: Handles API limits gracefully
- **Error Handling**: Clear messages for invalid tickers

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd Technical-Analysis-System

# Install dependencies
pip install -r requirements.txt
```

### Basic Usage

```bash
# Analyze any ticker
python3 simple_analyzer.py TICKER

# Examples:
python3 simple_analyzer.py AAPL
python3 simple_analyzer.py TSLA.L
python3 simple_analyzer.py RELIANCE.NS
```

### With Period Selection

```bash
# Specify analysis period
python3 simple_analyzer.py AAPL --period 1y
python3 simple_analyzer.py TSLA.L --period 3mo
```

## 📊 What You Get

### Success Output
```
🔍 Analyzing ticker: AAPL
============================================================
📊 Fetching market data...
✅ Data fetched: 22 trading days
🔬 Performing technical analysis...
📈 Creating charts...
✅ Analysis complete!

📊 ANALYSIS RESULTS FOR AAPL
============================================================

🎯 OVERALL ASSESSMENT
   Sentiment: BULLISH
   Confidence: 75%
   Bullish Score: 8
   Bearish Score: 2

📈 TREND ANALYSIS
   Direction: UPTREND
   Strength: 2.34
   Support Levels: [145.23, 142.18]
   Resistance Levels: [152.67, 155.89]

📉 MACD ANALYSIS
   Trend: BULLISH
   Zero Position: ABOVE_ZERO
   Histogram Trend: INCREASING
   MACD Strength: 1.25

🕯️ CANDLESTICK PATTERNS
   Bullish Patterns: ['HAMMER', 'ENGULFING_BULLISH']
   Bearish Patterns: []
   Total Patterns: 3

🎯 TRADING SIGNALS
   Buy Signals: 2
   Sell Signals: 0
   Risk Level: LOW

📊 CHARTS GENERATED
   Candlestick: AAPL_candlestick.html
   Macd: AAPL_macd.html
   Volume: AAPL_volume.html
```

### Error Output
```
❌ No data found for ticker 'INVALID123'. Please check the ticker symbol and try again.
Ticker: INVALID123
Period: 6mo
```

## 🎯 Supported Markets

### USA Market
- **Stocks**: AAPL, MSFT, GOOGL, AMZN, TSLA, META, NVDA, NFLX
- **Usage**: `python3 simple_analyzer.py AAPL`

### UK Market
- **Stocks**: TSLA.L, MSFT.L, GOOGL.L, AMZN.L, AAPL.L
- **Usage**: `python3 simple_analyzer.py TSLA.L`

### EU Market
- **Stocks**: TSLA.PA, MSFT.PA, GOOGL.PA, AMZN.PA, AAPL.PA
- **Usage**: `python3 simple_analyzer.py TSLA.PA`

### India Market
- **Stocks**: RELIANCE.NS, TCS.NS, INFY.NS, HDFC.NS, WIPRO.NS
- **Usage**: `python3 simple_analyzer.py RELIANCE.NS`

## 📈 Technical Analysis Features

### Japanese Candlestick Patterns
- **Single Candle**: Doji, Hammer, Hanging Man, Shooting Star, Inverted Hammer, Spinning Top, Marubozu
- **Two Candle**: Engulfing (Bullish/Bearish), Harami (Bullish/Bearish), Piercing Line, Dark Cloud
- **Three Candle**: Morning Star, Evening Star, Three White Soldiers, Three Black Crows

### Trend Analysis
- **Trendline Detection**: Automatic trendline identification
- **Support/Resistance**: Key price level identification
- **Trend Strength**: Quantitative trend measurement
- **Pivot Points**: High and low identification

### MACD Analysis
- **MACD Calculation**: Customizable parameters
- **Signal Analysis**: Bullish/bearish crossovers
- **Divergence Detection**: Price vs MACD divergence
- **Trend Confirmation**: MACD-based trend validation

## 🎨 Generated Charts

### Interactive HTML Charts
- **Candlestick Chart**: With pattern overlays
- **MACD Chart**: Momentum analysis with histogram
- **Volume Chart**: Volume analysis with price correlation

### File Naming
- Dots in tickers are replaced with underscores
- Example: `TSLA.L` becomes `TSLA_L_candlestick.html`

## 🛠️ System Requirements

- Python 3.7+
- Internet connection for market data
- Required packages (see requirements.txt)

## 📦 Dependencies

```
yfinance>=0.2.28
pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
seaborn>=0.12.0
plotly>=5.15.0
ta>=0.10.0
scikit-learn>=1.3.0
requests>=2.30.0
beautifulsoup4>=4.12.0
pytz>=2023.3
```

## 🎯 Usage Examples

### Valid Tickers
```bash
# USA stocks
python3 simple_analyzer.py AAPL
python3 simple_analyzer.py MSFT --period 1y

# UK stocks
python3 simple_analyzer.py TSLA.L
python3 simple_analyzer.py MSFT.L --period 3mo

# India stocks
python3 simple_analyzer.py RELIANCE.NS
python3 simple_analyzer.py TCS.NS --period 1y

# EU stocks
python3 simple_analyzer.py TSLA.PA
python3 simple_analyzer.py MSFT.PA --period 6mo
```

### Error Handling
```bash
# Invalid ticker
python3 simple_analyzer.py INVALID123
# Output: ❌ No data found for ticker 'INVALID123'. Please check the ticker symbol and try again.

# Delisted stock
python3 simple_analyzer.py DELISTED
# Output: ❌ Ticker 'DELISTED' not found or no data available. Please verify the ticker symbol.
```

## 🔧 Error Handling

### Data Not Found
- **Message**: "❌ No data found for ticker 'TICKER'. Please check the ticker symbol and try again."
- **Cause**: Invalid ticker, delisted stock, or no data available
- **Solution**: Verify ticker symbol and try again

### Rate Limiting
- **Message**: "Rate limited after 3 attempts"
- **Cause**: Too many API requests
- **Solution**: Wait and try again later

### Network Issues
- **Message**: "❌ Analysis failed for 'TICKER': [error details]"
- **Cause**: Network connectivity issues
- **Solution**: Check internet connection and try again

## 📊 Output Files

### Charts Generated
- `{TICKER}_candlestick.html` - Candlestick chart
- `{TICKER}_macd.html` - MACD analysis
- `{TICKER}_volume.html` - Volume analysis

## 🎉 Key Benefits

- ✅ **Full Ticker Support** - Works with any valid ticker symbol
- ✅ **Clear Error Messages** - Know exactly what went wrong
- ✅ **Rate Limiting** - Handles API limits gracefully
- ✅ **Retry Logic** - Automatic retries with proper delays
- ✅ **Professional Charts** - Interactive HTML charts
- ✅ **Comprehensive Analysis** - All technical indicators
- ✅ **Simple Usage** - Just provide ticker symbol

## 🚀 Quick Commands

```bash
# Test with valid ticker
python3 simple_analyzer.py AAPL

# Test with invalid ticker
python3 simple_analyzer.py INVALID123

# Test with UK ticker
python3 simple_analyzer.py TSLA.L

# Test with India ticker
python3 simple_analyzer.py RELIANCE.NS

# Test with different period
python3 simple_analyzer.py MSFT --period 1y
```

## 📝 License

This project is for educational and research purposes. Use at your own risk for any trading decisions.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📞 Support

For issues and questions, please create an issue in the repository.

---

**Your technical analysis system is ready for production use!** 🎯
