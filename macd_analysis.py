"""
MACD Analysis Module
Calculates MACD and provides trend confirmation signals
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

class MACDAnalysis:
    """MACD analysis for trend confirmation"""
    
    def __init__(self, fast_period: int = 12, slow_period: int = 26, signal_period: int = 9):
        """
        Initialize MACD analysis
        
        Args:
            fast_period: Fast EMA period
            slow_period: Slow EMA period  
            signal_period: Signal line EMA period
        """
        self.fast_period = fast_period
        self.slow_period = slow_period
        self.signal_period = signal_period
    
    def calculate_macd(self, data: pd.DataFrame, price_col: str = 'Close') -> pd.DataFrame:
        """
        Calculate MACD indicators
        
        Args:
            data: OHLCV DataFrame
            price_col: Column name for price data
        
        Returns:
            DataFrame with MACD indicators
        """
        df = data.copy()
        
        # Calculate EMAs
        df['EMA_Fast'] = df[price_col].ewm(span=self.fast_period).mean()
        df['EMA_Slow'] = df[price_col].ewm(span=self.slow_period).mean()
        
        # MACD Line
        df['MACD'] = df['EMA_Fast'] - df['EMA_Slow']
        
        # Signal Line
        df['MACD_Signal'] = df['MACD'].ewm(span=self.signal_period).mean()
        
        # Histogram
        df['MACD_Histogram'] = df['MACD'] - df['MACD_Signal']
        
        return df
    
    def identify_macd_signals(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Identify MACD trading signals
        
        Args:
            data: DataFrame with MACD indicators
        
        Returns:
            DataFrame with signal columns
        """
        df = data.copy()
        
        # Initialize signal columns
        df['MACD_Bullish_Cross'] = False
        df['MACD_Bearish_Cross'] = False
        df['MACD_Above_Zero'] = df['MACD'] > 0
        df['MACD_Below_Zero'] = df['MACD'] < 0
        df['MACD_Above_Signal'] = df['MACD'] > df['MACD_Signal']
        df['MACD_Below_Signal'] = df['MACD'] < df['MACD_Signal']
        
        # Detect crossovers
        for i in range(1, len(df)):
            # Bullish crossover (MACD crosses above signal)
            if (df.iloc[i-1]['MACD'] <= df.iloc[i-1]['MACD_Signal'] and 
                df.iloc[i]['MACD'] > df.iloc[i]['MACD_Signal']):
                df.iloc[i, df.columns.get_loc('MACD_Bullish_Cross')] = True
            
            # Bearish crossover (MACD crosses below signal)
            if (df.iloc[i-1]['MACD'] >= df.iloc[i-1]['MACD_Signal'] and 
                df.iloc[i]['MACD'] < df.iloc[i]['MACD_Signal']):
                df.iloc[i, df.columns.get_loc('MACD_Bearish_Cross')] = True
        
        return df
    
    def analyze_macd_divergence(self, data: pd.DataFrame, price_col: str = 'Close', 
                               lookback: int = 20) -> pd.DataFrame:
        """
        Analyze MACD divergence with price
        
        Args:
            data: DataFrame with MACD indicators
            price_col: Column name for price data
            lookback: Lookback period for divergence analysis
        
        Returns:
            DataFrame with divergence signals
        """
        df = data.copy()
        
        # Initialize divergence columns
        df['Bullish_Divergence'] = False
        df['Bearish_Divergence'] = False
        
        for i in range(lookback, len(df)):
            # Get recent data
            recent_data = df.iloc[i-lookback:i+1]
            
            # Find price and MACD peaks and troughs
            price_peaks = self._find_peaks(recent_data[price_col].values)
            price_troughs = self._find_troughs(recent_data[price_col].values)
            macd_peaks = self._find_peaks(recent_data['MACD'].values)
            macd_troughs = self._find_troughs(recent_data['MACD'].values)
            
            # Check for bullish divergence (price makes lower low, MACD makes higher low)
            if len(price_troughs) >= 2 and len(macd_troughs) >= 2:
                latest_price_trough = price_troughs[-1]
                prev_price_trough = price_troughs[-2]
                latest_macd_trough = macd_troughs[-1]
                prev_macd_trough = macd_troughs[-2]
                
                if (recent_data[price_col].iloc[latest_price_trough] < 
                    recent_data[price_col].iloc[prev_price_trough] and
                    recent_data['MACD'].iloc[latest_macd_trough] > 
                    recent_data['MACD'].iloc[prev_macd_trough]):
                    df.iloc[i, df.columns.get_loc('Bullish_Divergence')] = True
            
            # Check for bearish divergence (price makes higher high, MACD makes lower high)
            if len(price_peaks) >= 2 and len(macd_peaks) >= 2:
                latest_price_peak = price_peaks[-1]
                prev_price_peak = price_peaks[-2]
                latest_macd_peak = macd_peaks[-1]
                prev_macd_peak = macd_peaks[-2]
                
                if (recent_data[price_col].iloc[latest_price_peak] > 
                    recent_data[price_col].iloc[prev_price_peak] and
                    recent_data['MACD'].iloc[latest_macd_peak] < 
                    recent_data['MACD'].iloc[prev_macd_peak]):
                    df.iloc[i, df.columns.get_loc('Bearish_Divergence')] = True
        
        return df
    
    def _find_peaks(self, data: np.ndarray) -> List[int]:
        """Find peaks in data array"""
        peaks = []
        for i in range(1, len(data) - 1):
            if data[i] > data[i-1] and data[i] > data[i+1]:
                peaks.append(i)
        return peaks
    
    def _find_troughs(self, data: np.ndarray) -> List[int]:
        """Find troughs in data array"""
        troughs = []
        for i in range(1, len(data) - 1):
            if data[i] < data[i-1] and data[i] < data[i+1]:
                troughs.append(i)
        return troughs
    
    def get_macd_trend_strength(self, data: pd.DataFrame) -> Dict[str, float]:
        """
        Calculate MACD trend strength indicators
        
        Args:
            data: DataFrame with MACD indicators
        
        Returns:
            Dictionary with trend strength metrics
        """
        latest = data.iloc[-1]
        
        # MACD momentum
        macd_momentum = latest['MACD_Histogram']
        
        # MACD trend direction
        if latest['MACD'] > latest['MACD_Signal']:
            trend_direction = 'BULLISH'
        elif latest['MACD'] < latest['MACD_Signal']:
            trend_direction = 'BEARISH'
        else:
            trend_direction = 'NEUTRAL'
        
        # MACD position relative to zero
        if latest['MACD'] > 0:
            zero_position = 'ABOVE_ZERO'
        else:
            zero_position = 'BELOW_ZERO'
        
        # Histogram trend (increasing/decreasing)
        if len(data) >= 3:
            hist_trend = data['MACD_Histogram'].iloc[-3:].diff().iloc[-1]
            if hist_trend > 0:
                hist_trend_direction = 'INCREASING'
            elif hist_trend < 0:
                hist_trend_direction = 'DECREASING'
            else:
                hist_trend_direction = 'STABLE'
        else:
            hist_trend_direction = 'INSUFFICIENT_DATA'
        
        return {
            'macd_value': latest['MACD'],
            'signal_value': latest['MACD_Signal'],
            'histogram_value': macd_momentum,
            'trend_direction': trend_direction,
            'zero_position': zero_position,
            'histogram_trend': hist_trend_direction,
            'macd_strength': abs(latest['MACD']) / abs(latest['MACD_Signal']) if latest['MACD_Signal'] != 0 else 0
        }
    
    def get_macd_signals_summary(self, data: pd.DataFrame, days: int = 30) -> Dict[str, int]:
        """
        Get summary of MACD signals in recent period
        
        Args:
            data: DataFrame with MACD signals
            days: Number of recent days to analyze
        
        Returns:
            Dictionary with signal counts
        """
        recent_data = data.tail(days)
        
        return {
            'bullish_crosses': int(recent_data['MACD_Bullish_Cross'].sum()),
            'bearish_crosses': int(recent_data['MACD_Bearish_Cross'].sum()),
            'bullish_divergences': int(recent_data['Bullish_Divergence'].sum()),
            'bearish_divergences': int(recent_data['Bearish_Divergence'].sum()),
            'days_above_zero': int(recent_data['MACD_Above_Zero'].sum()),
            'days_below_zero': int(recent_data['MACD_Below_Zero'].sum())
        }
    
    def confirm_trend_with_macd(self, price_data: pd.DataFrame, 
                               trend_direction: str) -> Dict[str, any]:
        """
        Confirm trend direction using MACD analysis
        
        Args:
            price_data: OHLCV DataFrame
            trend_direction: Trend direction from other analysis ('UPTREND', 'DOWNTREND', 'SIDEWAYS')
        
        Returns:
            Dictionary with trend confirmation
        """
        # Calculate MACD
        macd_data = self.calculate_macd(price_data)
        macd_data = self.identify_macd_signals(macd_data)
        macd_data = self.analyze_macd_divergence(macd_data)
        
        # Get MACD trend strength
        macd_strength = self.get_macd_trend_strength(macd_data)
        
        # Determine confirmation
        confirmation = 'NEUTRAL'
        confidence = 0.5
        
        if trend_direction == 'UPTREND':
            if (macd_strength['trend_direction'] == 'BULLISH' and 
                macd_strength['zero_position'] == 'ABOVE_ZERO'):
                confirmation = 'CONFIRMED'
                confidence = 0.8
            elif (macd_strength['trend_direction'] == 'BEARISH' or 
                  macd_strength['zero_position'] == 'BELOW_ZERO'):
                confirmation = 'WEAKENED'
                confidence = 0.3
        
        elif trend_direction == 'DOWNTREND':
            if (macd_strength['trend_direction'] == 'BEARISH' and 
                macd_strength['zero_position'] == 'BELOW_ZERO'):
                confirmation = 'CONFIRMED'
                confidence = 0.8
            elif (macd_strength['trend_direction'] == 'BULLISH' or 
                  macd_strength['zero_position'] == 'ABOVE_ZERO'):
                confirmation = 'WEAKENED'
                confidence = 0.3
        
        return {
            'trend_confirmation': confirmation,
            'confidence_level': confidence,
            'macd_analysis': macd_strength,
            'recent_signals': self.get_macd_signals_summary(macd_data)
        }

# Example usage and testing
if __name__ == "__main__":
    # Create sample data for testing
    dates = pd.date_range('2024-01-01', periods=100, freq='D')
    np.random.seed(42)
    
    # Generate trending sample data
    base_price = 100
    trend = 0.05  # Slight upward trend
    noise = np.random.normal(0, 1.5, 100)
    
    prices = [base_price]
    for i in range(1, 100):
        price_change = trend + noise[i]
        prices.append(prices[-1] + price_change)
    
    sample_data = pd.DataFrame({
        'Date': dates,
        'Open': [p + np.random.normal(0, 0.3) for p in prices],
        'High': [p + abs(np.random.normal(0, 0.8)) for p in prices],
        'Low': [p - abs(np.random.normal(0, 0.8)) for p in prices],
        'Close': prices,
        'Volume': np.random.randint(1000, 10000, 100)
    })
    
    # Test MACD analysis
    macd_analyzer = MACDAnalysis()
    
    print("MACD Analysis Results:")
    print("=" * 50)
    
    # Calculate MACD
    macd_data = macd_analyzer.calculate_macd(sample_data)
    macd_data = macd_analyzer.identify_macd_signals(macd_data)
    macd_data = macd_analyzer.analyze_macd_divergence(macd_data)
    
    # Get MACD trend strength
    strength = macd_analyzer.get_macd_trend_strength(macd_data)
    print(f"MACD Value: {strength['macd_value']:.4f}")
    print(f"Signal Value: {strength['signal_value']:.4f}")
    print(f"Trend Direction: {strength['trend_direction']}")
    print(f"Zero Position: {strength['zero_position']}")
    print(f"Histogram Trend: {strength['histogram_trend']}")
    
    # Get signals summary
    signals = macd_analyzer.get_macd_signals_summary(macd_data)
    print(f"\nRecent Signals (last 30 days):")
    for signal, count in signals.items():
        print(f"{signal}: {count}")
    
    # Test trend confirmation
    confirmation = macd_analyzer.confirm_trend_with_macd(sample_data, 'UPTREND')
    print(f"\nTrend Confirmation:")
    print(f"Confirmation: {confirmation['trend_confirmation']}")
    print(f"Confidence: {confirmation['confidence_level']:.2f}")
