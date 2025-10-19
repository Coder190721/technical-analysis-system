# Simple Technical Analysis Tool - Usage Guide

## 🎯 **Restructured Code for Full Ticker Symbols**

I've restructured the code to take full ticker symbols and provide clear error messages when data is not found.

## 🚀 **How to Use:**

### **1. Basic Usage:**

```bash
# Analyze any ticker
python3 simple_analyzer.py TICKER

# Examples:
python3 simple_analyzer.py AAPL
python3 simple_analyzer.py TSLA.L
python3 simple_analyzer.py RELIANCE.NS
python3 simple_analyzer.py MSFT
```

### **2. With Period Selection:**

```bash
# Specify analysis period
python3 simple_analyzer.py AAPL --period 1y
python3 simple_analyzer.py TSLA.L --period 3mo
python3 simple_analyzer.py RELIANCE.NS --period 2y
```

## 📊 **What You Get:**

### **Success Case:**
```
🔍 Analyzing ticker: AAPL
============================================================
📊 Fetching market data...
   Attempt 1/3...
✅ Data fetched: 22 trading days
   Date range: 2024-09-18 to 2024-10-17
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
   Buy Signal Details:
     • Strong bullish pattern detected
     • Confirmed uptrend with MACD confirmation

📊 CHARTS GENERATED
   Candlestick: AAPL_candlestick.html
   Macd: AAPL_macd.html
   Volume: AAPL_volume.html

💡 Open the HTML files in your browser to view the charts
```

### **Error Case (Data Not Found):**
```
🔍 Analyzing ticker: INVALID123
============================================================
📊 Fetching market data...
   Attempt 1/3...
   Empty data, retrying in 2.0 seconds...
   Attempt 2/3...
   Empty data, retrying in 2.0 seconds...
   Attempt 3/3...

❌ No data found for ticker 'INVALID123'. Please check the ticker symbol and try again.
Ticker: INVALID123
Period: 6mo
```

## 🎯 **Key Features:**

### **1. Full Ticker Support:**
- **USA Stocks**: AAPL, MSFT, GOOGL, AMZN, TSLA
- **UK Stocks**: TSLA.L, MSFT.L, GOOGL.L
- **EU Stocks**: TSLA.PA, MSFT.PA, GOOGL.PA
- **India Stocks**: RELIANCE.NS, TCS.NS, INFY.NS
- **Commodities**: GOLD, OIL, SILVER (as tickers)

### **2. Clear Error Messages:**
- **Data Not Found**: Clear message when ticker doesn't exist
- **Rate Limiting**: Handles API limits gracefully
- **Invalid Tickers**: Specific error messages
- **Network Issues**: Retry logic with delays

### **3. Comprehensive Analysis:**
- **Overall Assessment**: Sentiment and confidence
- **Trend Analysis**: Direction, strength, support/resistance
- **MACD Analysis**: Momentum confirmation
- **Pattern Recognition**: Japanese candlestick patterns
- **Trading Signals**: Buy/sell recommendations

### **4. Professional Charts:**
- **Candlestick Chart**: With pattern overlays
- **MACD Chart**: Momentum analysis
- **Volume Chart**: Volume analysis
- **Interactive**: Open in browser

## 🛠️ **Code Structure:**

### **Main Components:**
- `simple_analyzer.py` - Main analysis tool
- `run_analysis.py` - Example usage script
- `test_simple_analyzer.py` - Test script

### **Key Methods:**
- `analyze_ticker(ticker, period)` - Main analysis function
- `_fetch_ticker_data()` - Data fetching with retry logic
- `_perform_analysis()` - Technical analysis
- `_create_charts()` - Chart generation

## 🎯 **Usage Examples:**

### **Valid Tickers:**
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

### **Invalid Tickers (Error Messages):**
```bash
# Invalid ticker
python3 simple_analyzer.py INVALID123
# Output: ❌ No data found for ticker 'INVALID123'. Please check the ticker symbol and try again.

# Delisted stock
python3 simple_analyzer.py DELISTED
# Output: ❌ Ticker 'DELISTED' not found or no data available. Please verify the ticker symbol.
```

## 🔧 **Error Handling:**

### **1. Data Not Found:**
- **Message**: "❌ No data found for ticker 'TICKER'. Please check the ticker symbol and try again."
- **Cause**: Invalid ticker, delisted stock, or no data available
- **Solution**: Verify ticker symbol and try again

### **2. Rate Limiting:**
- **Message**: "Rate limited after 3 attempts"
- **Cause**: Too many API requests
- **Solution**: Wait and try again later

### **3. Network Issues:**
- **Message**: "❌ Analysis failed for 'TICKER': [error details]"
- **Cause**: Network connectivity issues
- **Solution**: Check internet connection and try again

## 📊 **Output Files:**

### **Charts Generated:**
- `{TICKER}_candlestick.html` - Candlestick chart
- `{TICKER}_macd.html` - MACD analysis
- `{TICKER}_volume.html` - Volume analysis

### **File Naming:**
- Dots in tickers are replaced with underscores
- Example: `TSLA.L` becomes `TSLA_L_candlestick.html`

## 🎯 **Quick Commands:**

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

## 🎉 **Benefits:**

- ✅ **Full Ticker Support** - Works with any valid ticker symbol
- ✅ **Clear Error Messages** - Know exactly what went wrong
- ✅ **Rate Limiting** - Handles API limits gracefully
- ✅ **Retry Logic** - Automatic retries with delays
- ✅ **Professional Charts** - Interactive HTML charts
- ✅ **Comprehensive Analysis** - All technical indicators
- ✅ **Simple Usage** - Just provide ticker symbol

## 🚀 **Ready to Use:**

The restructured code is now ready for production use:

1. **Provide Ticker**: `python3 simple_analyzer.py TICKER`
2. **Get Analysis**: Complete technical analysis or clear error message
3. **View Charts**: Open generated HTML files in browser
4. **Handle Errors**: Clear error messages for invalid tickers

**Your technical analysis system now handles full ticker symbols with proper error handling!** 🎯
