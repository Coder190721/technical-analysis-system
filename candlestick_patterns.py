"""
Japanese Candlestick Pattern Recognition Module
Identifies various candlestick patterns for technical analysis
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

class CandlestickPatterns:
    """Recognizes Japanese candlestick patterns in OHLCV data"""
    
    def __init__(self):
        self.patterns = {}
        self.pattern_descriptions = {
            # Single Candle Patterns
            'DOJI': 'Market indecision - open and close are nearly equal',
            'HAMMER': 'Bullish reversal - small body at top of range with long lower shadow',
            'HANGING_MAN': 'Bearish reversal - small body at top of range with long lower shadow',
            'SHOOTING_STAR': 'Bearish reversal - small body at bottom of range with long upper shadow',
            'INVERTED_HAMMER': 'Bullish reversal - small body at bottom of range with long upper shadow',
            'SPINNING_TOP': 'Indecision - small body with shadows on both sides',
            'MARUBOZU': 'Strong momentum - body takes up most of the range',
            
            # Two Candle Patterns
            'ENGULFING_BULLISH': 'Bullish reversal - second candle engulfs first bearish candle',
            'ENGULFING_BEARISH': 'Bearish reversal - second candle engulfs first bullish candle',
            'HARAMI_BULLISH': 'Bullish reversal - small candle inside previous large candle',
            'HARAMI_BEARISH': 'Bearish reversal - small candle inside previous large candle',
            'PIERCING_LINE': 'Bullish reversal - second candle opens below first close, closes above first midpoint',
            'DARK_CLOUD': 'Bearish reversal - second candle opens above first close, closes below first midpoint',
            
            # Three Candle Patterns
            'MORNING_STAR': 'Bullish reversal - bearish candle, doji/gap, bullish candle',
            'EVENING_STAR': 'Bearish reversal - bullish candle, doji/gap, bearish candle',
            'THREE_WHITE_SOLDIERS': 'Strong bullish continuation - three consecutive bullish candles',
            'THREE_BLACK_CROWS': 'Strong bearish continuation - three consecutive bearish candles'
        }
    
    def calculate_candle_properties(self, data: pd.DataFrame) -> pd.DataFrame:
        """Calculate basic candle properties"""
        df = data.copy()
        
        # Basic properties
        df['Body'] = abs(df['Close'] - df['Open'])
        df['Upper_Shadow'] = df['High'] - df[['Open', 'Close']].max(axis=1)
        df['Lower_Shadow'] = df[['Open', 'Close']].min(axis=1) - df['Low']
        df['Total_Range'] = df['High'] - df['Low']
        df['Body_Ratio'] = df['Body'] / df['Total_Range']
        df['Upper_Shadow_Ratio'] = df['Upper_Shadow'] / df['Total_Range']
        df['Lower_Shadow_Ratio'] = df['Lower_Shadow'] / df['Total_Range']
        
        # Candle type
        df['Is_Bullish'] = df['Close'] > df['Open']
        df['Is_Bearish'] = df['Close'] < df['Open']
        df['Is_Doji'] = df['Body'] <= (df['Total_Range'] * 0.1)
        
        return df
    
    def identify_single_candle_patterns(self, df: pd.DataFrame) -> pd.DataFrame:
        """Identify single candle patterns"""
        patterns = df.copy()
        
        # Doji
        patterns['DOJI'] = patterns['Is_Doji']
        
        # Hammer (bullish reversal)
        patterns['HAMMER'] = (
            (patterns['Lower_Shadow_Ratio'] > 0.6) &
            (patterns['Upper_Shadow_Ratio'] < 0.1) &
            (patterns['Body_Ratio'] < 0.3) &
            patterns['Is_Bullish']
        )
        
        # Hanging Man (bearish reversal)
        patterns['HANGING_MAN'] = (
            (patterns['Lower_Shadow_Ratio'] > 0.6) &
            (patterns['Upper_Shadow_Ratio'] < 0.1) &
            (patterns['Body_Ratio'] < 0.3) &
            patterns['Is_Bearish']
        )
        
        # Shooting Star (bearish reversal)
        patterns['SHOOTING_STAR'] = (
            (patterns['Upper_Shadow_Ratio'] > 0.6) &
            (patterns['Lower_Shadow_Ratio'] < 0.1) &
            (patterns['Body_Ratio'] < 0.3) &
            patterns['Is_Bearish']
        )
        
        # Inverted Hammer (bullish reversal)
        patterns['INVERTED_HAMMER'] = (
            (patterns['Upper_Shadow_Ratio'] > 0.6) &
            (patterns['Lower_Shadow_Ratio'] < 0.1) &
            (patterns['Body_Ratio'] < 0.3) &
            patterns['Is_Bullish']
        )
        
        # Spinning Top
        patterns['SPINNING_TOP'] = (
            (patterns['Body_Ratio'] < 0.3) &
            (patterns['Upper_Shadow_Ratio'] > 0.2) &
            (patterns['Lower_Shadow_Ratio'] > 0.2)
        )
        
        # Marubozu
        patterns['MARUBOZU'] = (
            (patterns['Body_Ratio'] > 0.8) &
            (patterns['Upper_Shadow_Ratio'] < 0.1) &
            (patterns['Lower_Shadow_Ratio'] < 0.1)
        )
        
        return patterns
    
    def identify_two_candle_patterns(self, df: pd.DataFrame) -> pd.DataFrame:
        """Identify two candle patterns"""
        patterns = df.copy()
        
        # Initialize pattern columns
        patterns['ENGULFING_BULLISH'] = False
        patterns['ENGULFING_BEARISH'] = False
        patterns['HARAMI_BULLISH'] = False
        patterns['HARAMI_BEARISH'] = False
        patterns['PIERCING_LINE'] = False
        patterns['DARK_CLOUD'] = False
        
        for i in range(1, len(patterns)):
            prev = patterns.iloc[i-1]
            curr = patterns.iloc[i]
            
            # Engulfing patterns
            if (prev['Is_Bearish'] and curr['Is_Bullish'] and 
                curr['Open'] < prev['Close'] and curr['Close'] > prev['Open']):
                patterns.iloc[i, patterns.columns.get_loc('ENGULFING_BULLISH')] = True
            
            if (prev['Is_Bullish'] and curr['Is_Bearish'] and 
                curr['Open'] > prev['Close'] and curr['Close'] < prev['Open']):
                patterns.iloc[i, patterns.columns.get_loc('ENGULFING_BEARISH')] = True
            
            # Harami patterns
            if (prev['Is_Bearish'] and curr['Is_Bullish'] and 
                curr['Open'] > prev['Close'] and curr['Close'] < prev['Open']):
                patterns.iloc[i, patterns.columns.get_loc('HARAMI_BULLISH')] = True
            
            if (prev['Is_Bullish'] and curr['Is_Bearish'] and 
                curr['Open'] < prev['Close'] and curr['Close'] > prev['Open']):
                patterns.iloc[i, patterns.columns.get_loc('HARAMI_BEARISH')] = True
            
            # Piercing Line
            if (prev['Is_Bearish'] and curr['Is_Bullish'] and 
                curr['Open'] < prev['Low'] and 
                curr['Close'] > (prev['Open'] + prev['Close']) / 2):
                patterns.iloc[i, patterns.columns.get_loc('PIERCING_LINE')] = True
            
            # Dark Cloud
            if (prev['Is_Bullish'] and curr['Is_Bearish'] and 
                curr['Open'] > prev['High'] and 
                curr['Close'] < (prev['Open'] + prev['Close']) / 2):
                patterns.iloc[i, patterns.columns.get_loc('DARK_CLOUD')] = True
        
        return patterns
    
    def identify_three_candle_patterns(self, df: pd.DataFrame) -> pd.DataFrame:
        """Identify three candle patterns"""
        patterns = df.copy()
        
        # Initialize pattern columns
        patterns['MORNING_STAR'] = False
        patterns['EVENING_STAR'] = False
        patterns['THREE_WHITE_SOLDIERS'] = False
        patterns['THREE_BLACK_CROWS'] = False
        
        for i in range(2, len(patterns)):
            first = patterns.iloc[i-2]
            second = patterns.iloc[i-1]
            third = patterns.iloc[i]
            
            # Morning Star
            if (first['Is_Bearish'] and 
                (second['Is_Doji'] or (second['Close'] < first['Close'] and second['Open'] < first['Close'])) and
                third['Is_Bullish'] and third['Close'] > (first['Open'] + first['Close']) / 2):
                patterns.iloc[i, patterns.columns.get_loc('MORNING_STAR')] = True
            
            # Evening Star
            if (first['Is_Bullish'] and 
                (second['Is_Doji'] or (second['Close'] > first['Close'] and second['Open'] > first['Close'])) and
                third['Is_Bearish'] and third['Close'] < (first['Open'] + first['Close']) / 2):
                patterns.iloc[i, patterns.columns.get_loc('EVENING_STAR')] = True
            
            # Three White Soldiers
            if (first['Is_Bullish'] and second['Is_Bullish'] and third['Is_Bullish'] and
                second['Close'] > first['Close'] and third['Close'] > second['Close']):
                patterns.iloc[i, patterns.columns.get_loc('THREE_WHITE_SOLDIERS')] = True
            
            # Three Black Crows
            if (first['Is_Bearish'] and second['Is_Bearish'] and third['Is_Bearish'] and
                second['Close'] < first['Close'] and third['Close'] < second['Close']):
                patterns.iloc[i, patterns.columns.get_loc('THREE_BLACK_CROWS')] = True
        
        return patterns
    
    def analyze_patterns(self, data: pd.DataFrame) -> pd.DataFrame:
        """Complete pattern analysis on OHLCV data"""
        # Calculate basic properties
        df = self.calculate_candle_properties(data)
        
        # Identify patterns
        df = self.identify_single_candle_patterns(df)
        df = self.identify_two_candle_patterns(df)
        df = self.identify_three_candle_patterns(df)
        
        return df
    
    def get_pattern_summary(self, df: pd.DataFrame) -> Dict[str, int]:
        """Get summary of all patterns found"""
        pattern_columns = [col for col in df.columns if col in self.pattern_descriptions.keys()]
        summary = {}
        
        for pattern in pattern_columns:
            count = df[pattern].sum()
            if count > 0:
                summary[pattern] = int(count)
        
        return summary
    
    def get_recent_patterns(self, df: pd.DataFrame, days: int = 5) -> pd.DataFrame:
        """Get patterns from recent days"""
        recent_data = df.tail(days)
        pattern_columns = [col for col in df.columns if col in self.pattern_descriptions.keys()]
        
        recent_patterns = recent_data[pattern_columns + ['Date'] if 'Date' in df.columns else pattern_columns]
        return recent_patterns[recent_patterns[pattern_columns].any(axis=1)]
    
    def get_bullish_patterns(self, df: pd.DataFrame) -> List[str]:
        """Get list of bullish patterns found"""
        bullish_patterns = [
            'HAMMER', 'INVERTED_HAMMER', 'ENGULFING_BULLISH', 'HARAMI_BULLISH',
            'PIERCING_LINE', 'MORNING_STAR', 'THREE_WHITE_SOLDIERS'
        ]
        
        found_patterns = []
        for pattern in bullish_patterns:
            if pattern in df.columns and df[pattern].any():
                found_patterns.append(pattern)
        
        return found_patterns
    
    def get_bearish_patterns(self, df: pd.DataFrame) -> List[str]:
        """Get list of bearish patterns found"""
        bearish_patterns = [
            'HANGING_MAN', 'SHOOTING_STAR', 'ENGULFING_BEARISH', 'HARAMI_BEARISH',
            'DARK_CLOUD', 'EVENING_STAR', 'THREE_BLACK_CROWS'
        ]
        
        found_patterns = []
        for pattern in bearish_patterns:
            if pattern in df.columns and df[pattern].any():
                found_patterns.append(pattern)
        
        return found_patterns

# Example usage and testing
if __name__ == "__main__":
    # Create sample data for testing
    dates = pd.date_range('2024-01-01', periods=100, freq='D')
    np.random.seed(42)
    
    # Generate sample OHLCV data
    base_price = 100
    price_changes = np.random.normal(0, 2, 100)
    prices = [base_price]
    
    for change in price_changes[1:]:
        prices.append(prices[-1] + change)
    
    sample_data = pd.DataFrame({
        'Date': dates,
        'Open': [p + np.random.normal(0, 0.5) for p in prices],
        'High': [p + abs(np.random.normal(0, 1)) for p in prices],
        'Low': [p - abs(np.random.normal(0, 1)) for p in prices],
        'Close': prices,
        'Volume': np.random.randint(1000, 10000, 100)
    })
    
    # Test pattern recognition
    pattern_analyzer = CandlestickPatterns()
    analyzed_data = pattern_analyzer.analyze_patterns(sample_data)
    
    print("Pattern Analysis Results:")
    print("=" * 50)
    
    # Get pattern summary
    summary = pattern_analyzer.get_pattern_summary(analyzed_data)
    for pattern, count in summary.items():
        print(f"{pattern}: {count} occurrences")
    
    # Get recent patterns
    recent = pattern_analyzer.get_recent_patterns(analyzed_data, 10)
    print(f"\nRecent patterns (last 10 days): {len(recent)} found")
    
    # Get bullish/bearish patterns
    bullish = pattern_analyzer.get_bullish_patterns(analyzed_data)
    bearish = pattern_analyzer.get_bearish_patterns(analyzed_data)
    
    print(f"Bullish patterns found: {bullish}")
    print(f"Bearish patterns found: {bearish}")
