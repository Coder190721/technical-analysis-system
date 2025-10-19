"""
Trend Analysis Module
Identifies trendlines, support and resistance levels
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from scipy import stats
from sklearn.linear_model import LinearRegression
import warnings
warnings.filterwarnings('ignore')

class TrendAnalysis:
    """Analyzes trends, support and resistance levels"""
    
    def __init__(self, min_touches: int = 2, tolerance: float = 0.02):
        """
        Initialize trend analysis
        
        Args:
            min_touches: Minimum number of touches for trendline validation
            tolerance: Tolerance for trendline fitting (percentage)
        """
        self.min_touches = min_touches
        self.tolerance = tolerance
    
    def find_pivot_points(self, data: pd.DataFrame, window: int = 5) -> pd.DataFrame:
        """
        Find pivot highs and lows
        
        Args:
            data: OHLCV DataFrame
            window: Window size for pivot detection
        
        Returns:
            DataFrame with pivot points marked
        """
        df = data.copy()
        
        # Find pivot highs
        df['Pivot_High'] = False
        df['Pivot_Low'] = False
        
        for i in range(window, len(df) - window):
            # Check for pivot high
            is_pivot_high = True
            for j in range(i - window, i + window + 1):
                if j != i and df.iloc[j]['High'] >= df.iloc[i]['High']:
                    is_pivot_high = False
                    break
            
            if is_pivot_high:
                df.iloc[i, df.columns.get_loc('Pivot_High')] = True
            
            # Check for pivot low
            is_pivot_low = True
            for j in range(i - window, i + window + 1):
                if j != i and df.iloc[j]['Low'] <= df.iloc[i]['Low']:
                    is_pivot_low = False
                    break
            
            if is_pivot_low:
                df.iloc[i, df.columns.get_loc('Pivot_Low')] = True
        
        return df
    
    def find_support_resistance(self, data: pd.DataFrame, window: int = 5) -> Dict[str, List[float]]:
        """
        Find support and resistance levels
        
        Args:
            data: OHLCV DataFrame
            window: Window for pivot detection
        
        Returns:
            Dictionary with support and resistance levels
        """
        df = self.find_pivot_points(data, window)
        
        # Get pivot highs and lows
        pivot_highs = df[df['Pivot_High']]['High'].values
        pivot_lows = df[df['Pivot_Low']]['Low'].values
        
        # Cluster similar levels
        support_levels = self._cluster_levels(pivot_lows)
        resistance_levels = self._cluster_levels(pivot_highs)
        
        return {
            'support': support_levels,
            'resistance': resistance_levels
        }
    
    def _cluster_levels(self, levels: np.ndarray, tolerance: float = 0.02) -> List[float]:
        """
        Cluster similar price levels
        
        Args:
            levels: Array of price levels
            tolerance: Tolerance for clustering
        
        Returns:
            List of clustered levels
        """
        if len(levels) == 0:
            return []
        
        levels = sorted(levels)
        clusters = []
        current_cluster = [levels[0]]
        
        for level in levels[1:]:
            if abs(level - current_cluster[-1]) / current_cluster[-1] <= tolerance:
                current_cluster.append(level)
            else:
                clusters.append(np.mean(current_cluster))
                current_cluster = [level]
        
        clusters.append(np.mean(current_cluster))
        return clusters
    
    def find_trendlines(self, data: pd.DataFrame, window: int = 5) -> Dict[str, List[Dict]]:
        """
        Find trendlines using pivot points
        
        Args:
            data: OHLCV DataFrame
            window: Window for pivot detection
        
        Returns:
            Dictionary with trendlines
        """
        df = self.find_pivot_points(data, window)
        
        # Get pivot points with their indices
        pivot_highs = df[df['Pivot_High']].copy()
        pivot_lows = df[df['Pivot_Low']].copy()
        
        pivot_highs['Index'] = pivot_highs.index
        pivot_lows['Index'] = pivot_lows.index
        
        # Find trendlines
        resistance_trendlines = self._find_trendlines_from_points(pivot_highs, 'High')
        support_trendlines = self._find_trendlines_from_points(pivot_lows, 'Low')
        
        return {
            'resistance_trendlines': resistance_trendlines,
            'support_trendlines': support_trendlines
        }
    
    def _find_trendlines_from_points(self, points: pd.DataFrame, price_col: str) -> List[Dict]:
        """
        Find trendlines from pivot points
        
        Args:
            points: DataFrame with pivot points
            price_col: Column name for price values
        
        Returns:
            List of trendline dictionaries
        """
        if len(points) < 2:
            return []
        
        trendlines = []
        points_list = points[['Index', price_col]].values
        
        # Try all combinations of points
        for i in range(len(points_list)):
            for j in range(i + 1, len(points_list)):
                point1 = points_list[i]
                point2 = points_list[j]
                
                # Calculate trendline
                slope = (point2[1] - point1[1]) / (point2[0] - point1[0])
                intercept = point1[1] - slope * point1[0]
                
                # Count touches
                touches = self._count_trendline_touches(points_list, slope, intercept)
                
                if touches >= self.min_touches:
                    trendlines.append({
                        'slope': slope,
                        'intercept': intercept,
                        'touches': touches,
                        'start_index': int(point1[0]),
                        'end_index': int(point2[0]),
                        'start_price': point1[1],
                        'end_price': point2[1]
                    })
        
        # Sort by number of touches (descending)
        trendlines.sort(key=lambda x: x['touches'], reverse=True)
        
        return trendlines
    
    def _count_trendline_touches(self, points: np.ndarray, slope: float, intercept: float) -> int:
        """
        Count how many points touch the trendline
        
        Args:
            points: Array of [index, price] points
            slope: Trendline slope
            intercept: Trendline intercept
        
        Returns:
            Number of touches
        """
        touches = 0
        for point in points:
            expected_price = slope * point[0] + intercept
            if abs(point[1] - expected_price) / expected_price <= self.tolerance:
                touches += 1
        
        return touches
    
    def calculate_trend_strength(self, data: pd.DataFrame, window: int = 20) -> pd.DataFrame:
        """
        Calculate trend strength using various methods
        
        Args:
            data: OHLCV DataFrame
            window: Window for calculations
        
        Returns:
            DataFrame with trend strength indicators
        """
        df = data.copy()
        
        # Simple Moving Average
        df['SMA'] = df['Close'].rolling(window=window).mean()
        
        # Exponential Moving Average
        df['EMA'] = df['Close'].ewm(span=window).mean()
        
        # Trend direction
        df['Trend_Up'] = df['Close'] > df['SMA']
        df['Trend_Down'] = df['Close'] < df['SMA']
        
        # Price position relative to SMA
        df['Price_vs_SMA'] = (df['Close'] - df['SMA']) / df['SMA'] * 100
        
        # Trend strength (ADX-like calculation)
        df['High_Low'] = df['High'] - df['Low']
        df['High_Close'] = abs(df['High'] - df['Close'].shift(1))
        df['Low_Close'] = abs(df['Low'] - df['Close'].shift(1))
        
        df['True_Range'] = df[['High_Low', 'High_Close', 'Low_Close']].max(axis=1)
        df['ATR'] = df['True_Range'].rolling(window=window).mean()
        
        # Trend strength based on price movement vs ATR
        df['Trend_Strength'] = abs(df['Close'].pct_change()) / (df['ATR'] / df['Close'].shift(1)) * 100
        
        return df
    
    def identify_trend_changes(self, data: pd.DataFrame, window: int = 20) -> pd.DataFrame:
        """
        Identify potential trend changes
        
        Args:
            data: OHLCV DataFrame
            window: Window for trend calculation
        
        Returns:
            DataFrame with trend change signals
        """
        df = self.calculate_trend_strength(data, window)
        
        # Trend change signals
        df['Trend_Change_Up'] = (
            (df['Trend_Up'] != df['Trend_Up'].shift(1)) &
            (df['Trend_Up'] == True)
        )
        
        df['Trend_Change_Down'] = (
            (df['Trend_Down'] != df['Trend_Down'].shift(1)) &
            (df['Trend_Down'] == True)
        )
        
        # Strong trend change (with volume confirmation)
        if 'Volume' in df.columns:
            volume_avg = df['Volume'].rolling(window=window).mean()
            df['Volume_Spike'] = df['Volume'] > (volume_avg * 1.5)
            
            df['Strong_Trend_Change_Up'] = df['Trend_Change_Up'] & df['Volume_Spike']
            df['Strong_Trend_Change_Down'] = df['Trend_Change_Down'] & df['Volume_Spike']
        
        return df
    
    def get_current_trend(self, data: pd.DataFrame, window: int = 20) -> Dict[str, any]:
        """
        Get current trend analysis
        
        Args:
            data: OHLCV DataFrame
            window: Window for calculations
        
        Returns:
            Dictionary with current trend information
        """
        df = self.calculate_trend_strength(data, window)
        latest = df.iloc[-1]
        
        # Determine trend direction
        if latest['Trend_Up']:
            trend_direction = 'UPTREND'
        elif latest['Trend_Down']:
            trend_direction = 'DOWNTREND'
        else:
            trend_direction = 'SIDEWAYS'
        
        # Get support and resistance
        levels = self.find_support_resistance(data)
        
        # Get trendlines
        trendlines = self.find_trendlines(data)
        
        return {
            'trend_direction': trend_direction,
            'trend_strength': latest['Trend_Strength'],
            'price_vs_sma': latest['Price_vs_SMA'],
            'support_levels': levels['support'],
            'resistance_levels': levels['resistance'],
            'resistance_trendlines': trendlines['resistance_trendlines'][:3],  # Top 3
            'support_trendlines': trendlines['support_trendlines'][:3]  # Top 3
        }

# Example usage and testing
if __name__ == "__main__":
    # Create sample data for testing
    dates = pd.date_range('2024-01-01', periods=100, freq='D')
    np.random.seed(42)
    
    # Generate trending sample data
    base_price = 100
    trend = 0.1  # Upward trend
    noise = np.random.normal(0, 2, 100)
    
    prices = [base_price]
    for i in range(1, 100):
        price_change = trend + noise[i]
        prices.append(prices[-1] + price_change)
    
    sample_data = pd.DataFrame({
        'Date': dates,
        'Open': [p + np.random.normal(0, 0.5) for p in prices],
        'High': [p + abs(np.random.normal(0, 1)) for p in prices],
        'Low': [p - abs(np.random.normal(0, 1)) for p in prices],
        'Close': prices,
        'Volume': np.random.randint(1000, 10000, 100)
    })
    
    # Test trend analysis
    trend_analyzer = TrendAnalysis()
    
    print("Trend Analysis Results:")
    print("=" * 50)
    
    # Find support and resistance
    levels = trend_analyzer.find_support_resistance(sample_data)
    print(f"Support levels: {[round(x, 2) for x in levels['support']]}")
    print(f"Resistance levels: {[round(x, 2) for x in levels['resistance']]}")
    
    # Find trendlines
    trendlines = trend_analyzer.find_trendlines(sample_data)
    print(f"\nResistance trendlines found: {len(trendlines['resistance_trendlines'])}")
    print(f"Support trendlines found: {len(trendlines['support_trendlines'])}")
    
    # Get current trend
    current_trend = trend_analyzer.get_current_trend(sample_data)
    print(f"\nCurrent trend: {current_trend['trend_direction']}")
    print(f"Trend strength: {current_trend['trend_strength']:.2f}")
    print(f"Price vs SMA: {current_trend['price_vs_sma']:.2f}%")
