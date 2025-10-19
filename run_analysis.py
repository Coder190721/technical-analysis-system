"""
Simple script to run technical analysis on any ticker
"""

from simple_analyzer import SimpleAnalyzer

def analyze_ticker(ticker: str, period: str = '6mo'):
    """
    Analyze a ticker and return results
    
    Args:
        ticker: Full ticker symbol (e.g., 'AAPL', 'TSLA.L', 'RELIANCE.NS')
        period: Analysis period
    
    Returns:
        Analysis results or error message
    """
    analyzer = SimpleAnalyzer()
    return analyzer.analyze_ticker(ticker, period)

def main():
    """Main function with examples"""
    
    print("🚀 Simple Technical Analysis Tool")
    print("=" * 50)
    print("This tool analyzes any ticker symbol and provides technical analysis")
    print("If data is not found, it returns a clear error message")
    print("=" * 50)
    
    # Example tickers to test
    example_tickers = [
        'AAPL',      # Apple (USA)
        'MSFT',      # Microsoft (USA)
        'TSLA.L',    # Tesla (UK)
        'RELIANCE.NS', # Reliance (India)
        'INVALID',   # Invalid ticker for testing
    ]
    
    print("\n📊 Testing with example tickers:")
    print("-" * 50)
    
    for ticker in example_tickers:
        print(f"\n🔍 Analyzing: {ticker}")
        print("-" * 30)
        
        results = analyze_ticker(ticker, '3mo')
        
        if results['success']:
            analysis = results['analysis']
            assessment = analysis['overall_assessment']
            
            print(f"✅ SUCCESS")
            print(f"   Sentiment: {assessment['sentiment']}")
            print(f"   Confidence: {assessment['confidence']:.1%}")
            print(f"   Data Points: {results['data_points']}")
            print(f"   Charts: {len(results['charts'])} generated")
            
        else:
            print(f"❌ ERROR: {results['error']}")
    
    print("\n" + "=" * 50)
    print("✅ Testing complete!")
    print("\n💡 Usage:")
    print("   python3 simple_analyzer.py TICKER")
    print("   python3 simple_analyzer.py AAPL")
    print("   python3 simple_analyzer.py TSLA.L --period 1y")

if __name__ == "__main__":
    main()
