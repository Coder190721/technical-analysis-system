"""
Simple Technical Analysis Tool
Takes full ticker symbols and provides analysis or clear error messages
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Tuple
import warnings
import time
import random
warnings.filterwarnings('ignore')

# Import our analysis modules
from data_fetcher import MarketDataFetcher
from candlestick_patterns import CandlestickPatterns
from trend_analysis import TrendAnalysis
from macd_analysis import MACDAnalysis
from chart_visualizer import ChartVisualizer

class SimpleAnalyzer:
    """Simple technical analysis tool for full ticker symbols"""
    
    def __init__(self):
        """Initialize the analyzer"""
        self.data_fetcher = MarketDataFetcher()
        self.pattern_analyzer = CandlestickPatterns()
        self.trend_analyzer = TrendAnalysis()
        self.macd_analyzer = MACDAnalysis()
        self.visualizer = ChartVisualizer()
    
    def analyze_ticker(self, ticker: str, period: str = '6mo') -> Dict:
        """
        Analyze a full ticker symbol
        
        Args:
            ticker: Full ticker symbol (e.g., 'AAPL', 'TSLA.L', 'RELIANCE.NS')
            period: Analysis period ('1mo', '3mo', '6mo', '1y', '2y')
        
        Returns:
            Dictionary with analysis results or error message
        """
        print(f"🔍 Analyzing ticker: {ticker}")
        print("=" * 60)
        
        try:
            # Step 1: Fetch data
            print("📊 Fetching market data...")
            data = self._fetch_ticker_data(ticker, period)
            
            if data.empty:
                return {
                    'success': False,
                    'error': f"❌ No data found for ticker '{ticker}'. Please check the ticker symbol and try again.",
                    'ticker': ticker,
                    'period': period
                }
            
            print(f"✅ Data fetched: {len(data)} trading days")
            print(f"   Date range: {data.index[0].strftime('%Y-%m-%d')} to {data.index[-1].strftime('%Y-%m-%d')}")
            
            # Step 2: Perform analysis
            print("🔬 Performing technical analysis...")
            analysis_results = self._perform_analysis(data, ticker)
            
            # Step 3: Create charts
            print("📈 Creating charts...")
            chart_files = self._create_charts(data, ticker)
            
            # Step 4: Compile results
            results = {
                'success': True,
                'ticker': ticker,
                'period': period,
                'data_points': len(data),
                'date_range': f"{data.index[0].strftime('%Y-%m-%d')} to {data.index[-1].strftime('%Y-%m-%d')}",
                'analysis': analysis_results,
                'charts': chart_files
            }
            
            print("✅ Analysis complete!")
            return results
            
        except Exception as e:
            error_msg = str(e).lower()
            if any(keyword in error_msg for keyword in ['not found', 'no data', 'invalid', 'delisted']):
                return {
                    'success': False,
                    'error': f"❌ Ticker '{ticker}' not found or no data available. Please verify the ticker symbol.",
                    'ticker': ticker,
                    'period': period
                }
            else:
                return {
                    'success': False,
                    'error': f"❌ Analysis failed for '{ticker}': {str(e)}",
                    'ticker': ticker,
                    'period': period
                }
    
    def _fetch_ticker_data(self, ticker: str, period: str) -> pd.DataFrame:
        """Fetch data for the ticker with retry logic"""
        import yfinance as yf
        
        max_retries = 3
        retry_delay = 2.0
        
        for attempt in range(max_retries):
            try:
                # Add rate limiting
                time.sleep(2.0)  # 2 second delay
                
                print(f"   Attempt {attempt + 1}/{max_retries}...")
                ticker_obj = yf.Ticker(ticker)
                data = ticker_obj.history(period=period)
                
                if data.empty:
                    if attempt < max_retries - 1:
                        print(f"   Empty data, retrying in {retry_delay} seconds...")
                        time.sleep(retry_delay)
                        continue
                    else:
                        return pd.DataFrame()
                
                # Add ticker info
                data['Ticker'] = ticker
                return data
                
            except Exception as e:
                error_msg = str(e).lower()
                if any(keyword in error_msg for keyword in ['rate limit', 'too many requests', '429']):
                    if attempt < max_retries - 1:
                        wait_time = retry_delay * (2 ** attempt) + random.uniform(0, 1)
                        print(f"   Rate limited, waiting {wait_time:.1f} seconds before retry...")
                        time.sleep(wait_time)
                        continue
                    else:
                        print(f"   Rate limited after {max_retries} attempts")
                        return pd.DataFrame()
                else:
                    print(f"   Error: {str(e)}")
                    return pd.DataFrame()
        
        return pd.DataFrame()
    
    def _perform_analysis(self, data: pd.DataFrame, ticker: str) -> Dict:
        """Perform technical analysis on the data"""
        
        # Pattern analysis
        pattern_data = self.pattern_analyzer.analyze_patterns(data)
        pattern_summary = self.pattern_analyzer.get_pattern_summary(pattern_data)
        bullish_patterns = self.pattern_analyzer.get_bullish_patterns(pattern_data)
        bearish_patterns = self.pattern_analyzer.get_bearish_patterns(pattern_data)
        
        # Trend analysis
        trend_data = self.trend_analyzer.get_current_trend(data)
        support_resistance = self.trend_analyzer.find_support_resistance(data)
        
        # MACD analysis
        macd_data = self.macd_analyzer.calculate_macd(data)
        macd_data = self.macd_analyzer.identify_macd_signals(macd_data)
        macd_strength = self.macd_analyzer.get_macd_trend_strength(macd_data)
        trend_confirmation = self.macd_analyzer.confirm_trend_with_macd(data, trend_data['trend_direction'])
        
        # Overall assessment
        overall_assessment = self._calculate_overall_assessment(
            pattern_summary, trend_data, macd_strength, trend_confirmation
        )
        
        # Trading signals
        trading_signals = self._generate_trading_signals(
            pattern_data, trend_data, macd_strength, trend_confirmation
        )
        
        return {
            'overall_assessment': overall_assessment,
            'trend_analysis': {
                'current_trend': trend_data,
                'support_resistance': support_resistance
            },
            'macd_analysis': {
                'macd_strength': macd_strength,
                'trend_confirmation': trend_confirmation
            },
            'pattern_analysis': {
                'summary': pattern_summary,
                'bullish_patterns': bullish_patterns,
                'bearish_patterns': bearish_patterns
            },
            'trading_signals': trading_signals
        }
    
    def _calculate_overall_assessment(self, pattern_summary: Dict, trend_data: Dict, 
                                    macd_strength: Dict, trend_confirmation: Dict) -> Dict:
        """Calculate overall assessment"""
        
        bullish_score = 0
        bearish_score = 0
        
        # Pattern scoring
        bullish_patterns = ['HAMMER', 'INVERTED_HAMMER', 'ENGULFING_BULLISH', 'HARAMI_BULLISH',
                           'PIERCING_LINE', 'MORNING_STAR', 'THREE_WHITE_SOLDIERS']
        bearish_patterns = ['HANGING_MAN', 'SHOOTING_STAR', 'ENGULFING_BEARISH', 'HARAMI_BEARISH',
                           'DARK_CLOUD', 'EVENING_STAR', 'THREE_BLACK_CROWS']
        
        for pattern, count in pattern_summary.items():
            if pattern in bullish_patterns:
                bullish_score += count * 2
            elif pattern in bearish_patterns:
                bearish_score += count * 2
        
        # Trend scoring
        if trend_data['trend_direction'] == 'UPTREND':
            bullish_score += 3
        elif trend_data['trend_direction'] == 'DOWNTREND':
            bearish_score += 3
        
        # MACD scoring
        if macd_strength['trend_direction'] == 'BULLISH':
            bullish_score += 2
        elif macd_strength['trend_direction'] == 'BEARISH':
            bearish_score += 2
        
        # Determine sentiment
        total_score = bullish_score + bearish_score
        if total_score == 0:
            sentiment = 'NEUTRAL'
            confidence = 0.5
        else:
            bullish_ratio = bullish_score / total_score
            if bullish_ratio > 0.6:
                sentiment = 'BULLISH'
                confidence = bullish_ratio
            elif bullish_ratio < 0.4:
                sentiment = 'BEARISH'
                confidence = 1 - bullish_ratio
            else:
                sentiment = 'NEUTRAL'
                confidence = 0.5
        
        return {
            'sentiment': sentiment,
            'confidence': round(confidence, 2),
            'bullish_score': bullish_score,
            'bearish_score': bearish_score,
            'total_score': total_score
        }
    
    def _generate_trading_signals(self, pattern_data: pd.DataFrame, trend_data: Dict,
                                macd_strength: Dict, trend_confirmation: Dict) -> Dict:
        """Generate trading signals"""
        
        signals = {
            'buy_signals': [],
            'sell_signals': [],
            'risk_level': 'MEDIUM'
        }
        
        # Check for strong buy signals
        recent_patterns = pattern_data.tail(5)
        if recent_patterns['ENGULFING_BULLISH'].any() or recent_patterns['MORNING_STAR'].any():
            signals['buy_signals'].append('Strong bullish pattern detected')
        
        if (trend_data['trend_direction'] == 'UPTREND' and 
            trend_confirmation['trend_confirmation'] == 'CONFIRMED'):
            signals['buy_signals'].append('Confirmed uptrend with MACD confirmation')
        
        # Check for strong sell signals
        if recent_patterns['ENGULFING_BEARISH'].any() or recent_patterns['EVENING_STAR'].any():
            signals['sell_signals'].append('Strong bearish pattern detected')
        
        if (trend_data['trend_direction'] == 'DOWNTREND' and 
            trend_confirmation['trend_confirmation'] == 'CONFIRMED'):
            signals['sell_signals'].append('Confirmed downtrend with MACD confirmation')
        
        # Risk assessment
        if len(signals['buy_signals']) > 2 and len(signals['sell_signals']) == 0:
            signals['risk_level'] = 'LOW'
        elif len(signals['sell_signals']) > 2 and len(signals['buy_signals']) == 0:
            signals['risk_level'] = 'HIGH'
        elif len(signals['buy_signals']) > 0 and len(signals['sell_signals']) > 0:
            signals['risk_level'] = 'HIGH'
        
        return signals
    
    def _create_charts(self, data: pd.DataFrame, ticker: str) -> Dict:
        """Create charts for the ticker"""
        chart_files = {}
        
        try:
            # Candlestick chart
            candlestick_fig = self.visualizer.create_candlestick_chart(
                data, f"{ticker} - Candlestick Analysis"
            )
            candlestick_file = f"{ticker.replace('.', '_')}_candlestick.html"
            self.visualizer.save_chart(candlestick_fig, candlestick_file)
            chart_files['candlestick'] = candlestick_file
            
            # MACD chart
            macd_data = self.macd_analyzer.calculate_macd(data)
            macd_fig = self.visualizer.create_macd_chart(macd_data, f"{ticker} - MACD Analysis")
            macd_file = f"{ticker.replace('.', '_')}_macd.html"
            self.visualizer.save_chart(macd_fig, macd_file)
            chart_files['macd'] = macd_file
            
            # Volume chart
            volume_fig = self.visualizer.create_volume_chart(data, f"{ticker} - Volume Analysis")
            volume_file = f"{ticker.replace('.', '_')}_volume.html"
            self.visualizer.save_chart(volume_fig, volume_file)
            chart_files['volume'] = volume_file
            
        except Exception as e:
            print(f"Warning: Error creating charts: {str(e)}")
            chart_files = {'error': str(e)}
        
        return chart_files

def main():
    """Main function for command line usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Analyze a ticker using technical analysis')
    parser.add_argument('ticker', help='Full ticker symbol (e.g., AAPL, TSLA.L, RELIANCE.NS)')
    parser.add_argument('--period', '-p', default='6mo',
                       choices=['1mo', '3mo', '6mo', '1y', '2y'],
                       help='Analysis period (default: 6mo)')
    
    args = parser.parse_args()
    
    # Initialize analyzer
    analyzer = SimpleAnalyzer()
    
    # Analyze ticker
    results = analyzer.analyze_ticker(args.ticker, args.period)
    
    if results['success']:
        # Display results
        display_results(results)
    else:
        # Display error
        print(f"\n{results['error']}")
        print(f"Ticker: {results['ticker']}")
        print(f"Period: {results['period']}")

def display_results(results):
    """Display analysis results"""
    
    analysis = results['analysis']
    assessment = analysis['overall_assessment']
    trend = analysis['trend_analysis']['current_trend']
    macd = analysis['macd_analysis']['macd_strength']
    patterns = analysis['pattern_analysis']
    signals = analysis['trading_signals']
    
    print(f"\n📊 ANALYSIS RESULTS FOR {results['ticker']}")
    print("=" * 60)
    
    # Overall Assessment
    print(f"\n🎯 OVERALL ASSESSMENT")
    print(f"   Sentiment: {assessment['sentiment']}")
    print(f"   Confidence: {assessment['confidence']:.1%}")
    print(f"   Bullish Score: {assessment['bullish_score']}")
    print(f"   Bearish Score: {assessment['bearish_score']}")
    
    # Trend Analysis
    print(f"\n📈 TREND ANALYSIS")
    print(f"   Direction: {trend['trend_direction']}")
    print(f"   Strength: {trend['trend_strength']:.2f}")
    print(f"   Support Levels: {[round(x, 2) for x in trend['support_levels']]}")
    print(f"   Resistance Levels: {[round(x, 2) for x in trend['resistance_levels']]}")
    
    # MACD Analysis
    print(f"\n📉 MACD ANALYSIS")
    print(f"   Trend: {macd['trend_direction']}")
    print(f"   Zero Position: {macd['zero_position']}")
    print(f"   Histogram Trend: {macd['histogram_trend']}")
    print(f"   MACD Strength: {macd['macd_strength']:.2f}")
    
    # Pattern Analysis
    print(f"\n🕯️ CANDLESTICK PATTERNS")
    print(f"   Bullish Patterns: {patterns['bullish_patterns']}")
    print(f"   Bearish Patterns: {patterns['bearish_patterns']}")
    print(f"   Total Patterns: {sum(patterns['summary'].values())}")
    
    # Trading Signals
    print(f"\n🎯 TRADING SIGNALS")
    print(f"   Buy Signals: {len(signals['buy_signals'])}")
    print(f"   Sell Signals: {len(signals['sell_signals'])}")
    print(f"   Risk Level: {signals['risk_level']}")
    
    if signals['buy_signals']:
        print("   Buy Signal Details:")
        for signal in signals['buy_signals']:
            print(f"     • {signal}")
    
    if signals['sell_signals']:
        print("   Sell Signal Details:")
        for signal in signals['sell_signals']:
            print(f"     • {signal}")
    
    # Charts
    if 'charts' in results and 'error' not in results['charts']:
        print(f"\n📊 CHARTS GENERATED")
        for chart_type, filename in results['charts'].items():
            print(f"   {chart_type.title()}: {filename}")
        print(f"\n💡 Open the HTML files in your browser to view the charts")

if __name__ == "__main__":
    main()
