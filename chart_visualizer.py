"""
Chart Visualization Module
Creates interactive and static charts for technical analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import seaborn as sns
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

class ChartVisualizer:
    """Creates various types of technical analysis charts"""
    
    def __init__(self, style: str = 'seaborn-v0_8'):
        """
        Initialize chart visualizer
        
        Args:
            style: Matplotlib style for charts
        """
        self.style = style
        plt.style.use(style)
        
        # Color schemes
        self.colors = {
            'bullish': '#26a69a',
            'bearish': '#ef5350',
            'neutral': '#ffa726',
            'volume': '#42a5f5',
            'macd': '#7e57c2',
            'signal': '#ff7043',
            'histogram': '#66bb6a'
        }
    
    def create_candlestick_chart(self, data: pd.DataFrame, title: str = "Candlestick Chart",
                                patterns: Optional[pd.DataFrame] = None,
                                trendlines: Optional[Dict] = None,
                                support_resistance: Optional[Dict] = None) -> go.Figure:
        """
        Create interactive candlestick chart with patterns and trendlines
        
        Args:
            data: OHLCV DataFrame
            title: Chart title
            patterns: DataFrame with pattern signals
            trendlines: Dictionary with trendline data
            support_resistance: Dictionary with support/resistance levels
        
        Returns:
            Plotly figure object
        """
        fig = go.Figure()
        
        # Add candlestick chart
        fig.add_trace(go.Candlestick(
            x=data.index if 'Date' not in data.columns else data['Date'],
            open=data['Open'],
            high=data['High'],
            low=data['Low'],
            close=data['Close'],
            name='Price',
            increasing_line_color=self.colors['bullish'],
            decreasing_line_color=self.colors['bearish']
        ))
        
        # Add patterns if provided
        if patterns is not None:
            pattern_columns = [col for col in patterns.columns 
                             if col in ['DOJI', 'HAMMER', 'HANGING_MAN', 'SHOOTING_STAR', 
                                      'INVERTED_HAMMER', 'ENGULFING_BULLISH', 'ENGULFING_BEARISH',
                                      'MORNING_STAR', 'EVENING_STAR']]
            
            for pattern in pattern_columns:
                pattern_data = patterns[patterns[pattern]]
                if not pattern_data.empty:
                    fig.add_trace(go.Scatter(
                        x=pattern_data.index if 'Date' not in pattern_data.columns else pattern_data['Date'],
                        y=pattern_data['High'] + (pattern_data['High'] - pattern_data['Low']) * 0.1,
                        mode='markers',
                        marker=dict(
                            symbol='triangle-up' if 'BULLISH' in pattern or 'HAMMER' in pattern else 'triangle-down',
                            size=10,
                            color=self.colors['bullish'] if 'BULLISH' in pattern or 'HAMMER' in pattern else self.colors['bearish']
                        ),
                        name=pattern,
                        text=pattern,
                        hovertemplate=f'<b>{pattern}</b><br>Date: %{{x}}<br>Price: %{{y}}<extra></extra>'
                    ))
        
        # Add support and resistance levels
        if support_resistance is not None:
            for level in support_resistance.get('support', []):
                fig.add_hline(
                    y=level,
                    line_dash="dash",
                    line_color="green",
                    annotation_text=f"Support: {level:.2f}",
                    annotation_position="bottom right"
                )
            
            for level in support_resistance.get('resistance', []):
                fig.add_hline(
                    y=level,
                    line_dash="dash", 
                    line_color="red",
                    annotation_text=f"Resistance: {level:.2f}",
                    annotation_position="top right"
                )
        
        # Add trendlines
        if trendlines is not None:
            for trendline in trendlines.get('support_trendlines', [])[:3]:  # Top 3
                x_vals = [trendline['start_index'], trendline['end_index']]
                y_vals = [trendline['start_price'], trendline['end_price']]
                fig.add_trace(go.Scatter(
                    x=x_vals,
                    y=y_vals,
                    mode='lines',
                    line=dict(color='green', width=2, dash='dash'),
                    name=f"Support Trendline ({trendline['touches']} touches)",
                    showlegend=True
                ))
            
            for trendline in trendlines.get('resistance_trendlines', [])[:3]:  # Top 3
                x_vals = [trendline['start_index'], trendline['end_index']]
                y_vals = [trendline['start_price'], trendline['end_price']]
                fig.add_trace(go.Scatter(
                    x=x_vals,
                    y=y_vals,
                    mode='lines',
                    line=dict(color='red', width=2, dash='dash'),
                    name=f"Resistance Trendline ({trendline['touches']} touches)",
                    showlegend=True
                ))
        
        # Update layout
        fig.update_layout(
            title=title,
            xaxis_title="Date",
            yaxis_title="Price",
            template="plotly_white",
            height=600,
            showlegend=True
        )
        
        # Update x-axis
        fig.update_xaxes(
            rangeslider_visible=False,
            type='date'
        )
        
        return fig
    
    def create_macd_chart(self, data: pd.DataFrame, title: str = "MACD Analysis") -> go.Figure:
        """
        Create MACD chart with histogram
        
        Args:
            data: DataFrame with MACD indicators
            title: Chart title
        
        Returns:
            Plotly figure object
        """
        fig = make_subplots(
            rows=2, cols=1,
            shared_xaxes=True,
            vertical_spacing=0.1,
            subplot_titles=('Price', 'MACD'),
            row_heights=[0.7, 0.3]
        )
        
        # Add price chart
        fig.add_trace(go.Candlestick(
            x=data.index if 'Date' not in data.columns else data['Date'],
            open=data['Open'],
            high=data['High'],
            low=data['Low'],
            close=data['Close'],
            name='Price',
            increasing_line_color=self.colors['bullish'],
            decreasing_line_color=self.colors['bearish']
        ), row=1, col=1)
        
        # Add MACD line
        fig.add_trace(go.Scatter(
            x=data.index if 'Date' not in data.columns else data['Date'],
            y=data['MACD'],
            mode='lines',
            name='MACD',
            line=dict(color=self.colors['macd'], width=2)
        ), row=2, col=1)
        
        # Add signal line
        fig.add_trace(go.Scatter(
            x=data.index if 'Date' not in data.columns else data['Date'],
            y=data['MACD_Signal'],
            mode='lines',
            name='Signal',
            line=dict(color=self.colors['signal'], width=2)
        ), row=2, col=1)
        
        # Add histogram
        colors = [self.colors['bullish'] if val >= 0 else self.colors['bearish'] 
                 for val in data['MACD_Histogram']]
        
        fig.add_trace(go.Bar(
            x=data.index if 'Date' not in data.columns else data['Date'],
            y=data['MACD_Histogram'],
            name='Histogram',
            marker_color=colors,
            opacity=0.7
        ), row=2, col=1)
        
        # Add zero line
        fig.add_hline(y=0, line_dash="dash", line_color="gray", row=2, col=1)
        
        # Update layout
        fig.update_layout(
            title=title,
            template="plotly_white",
            height=800,
            showlegend=True
        )
        
        # Update x-axis
        fig.update_xaxes(rangeslider_visible=False, type='date')
        
        return fig
    
    def create_volume_chart(self, data: pd.DataFrame, title: str = "Volume Analysis") -> go.Figure:
        """
        Create volume analysis chart
        
        Args:
            data: OHLCV DataFrame
            title: Chart title
        
        Returns:
            Plotly figure object
        """
        fig = make_subplots(
            rows=2, cols=1,
            shared_xaxes=True,
            vertical_spacing=0.1,
            subplot_titles=('Price', 'Volume'),
            row_heights=[0.7, 0.3]
        )
        
        # Add price chart
        fig.add_trace(go.Candlestick(
            x=data.index if 'Date' not in data.columns else data['Date'],
            open=data['Open'],
            high=data['High'],
            low=data['Low'],
            close=data['Close'],
            name='Price',
            increasing_line_color=self.colors['bullish'],
            decreasing_line_color=self.colors['bearish']
        ), row=1, col=1)
        
        # Add volume bars
        colors = [self.colors['bullish'] if data.iloc[i]['Close'] >= data.iloc[i]['Open'] 
                 else self.colors['bearish'] for i in range(len(data))]
        
        fig.add_trace(go.Bar(
            x=data.index if 'Date' not in data.columns else data['Date'],
            y=data['Volume'],
            name='Volume',
            marker_color=colors,
            opacity=0.7
        ), row=2, col=1)
        
        # Update layout
        fig.update_layout(
            title=title,
            template="plotly_white",
            height=600,
            showlegend=True
        )
        
        # Update x-axis
        fig.update_xaxes(rangeslider_visible=False, type='date')
        
        return fig
    
    def create_pattern_summary_chart(self, pattern_data: pd.DataFrame, 
                                   title: str = "Pattern Analysis Summary") -> go.Figure:
        """
        Create pattern summary visualization
        
        Args:
            pattern_data: DataFrame with pattern analysis
            title: Chart title
        
        Returns:
            Plotly figure object
        """
        # Get pattern counts
        pattern_columns = [col for col in pattern_data.columns 
                         if col in ['DOJI', 'HAMMER', 'HANGING_MAN', 'SHOOTING_STAR', 
                                  'INVERTED_HAMMER', 'ENGULFING_BULLISH', 'ENGULFING_BEARISH',
                                  'MORNING_STAR', 'EVENING_STAR', 'THREE_WHITE_SOLDIERS', 
                                  'THREE_BLACK_CROWS']]
        
        pattern_counts = {}
        for pattern in pattern_columns:
            count = pattern_data[pattern].sum()
            if count > 0:
                pattern_counts[pattern] = count
        
        if not pattern_counts:
            # Create empty figure if no patterns
            fig = go.Figure()
            fig.add_annotation(
                text="No patterns detected",
                xref="paper", yref="paper",
                x=0.5, y=0.5, showarrow=False,
                font=dict(size=16)
            )
            fig.update_layout(title=title, template="plotly_white")
            return fig
        
        # Create bar chart
        patterns = list(pattern_counts.keys())
        counts = list(pattern_counts.values())
        
        # Color patterns based on type
        colors = []
        for pattern in patterns:
            if any(bullish in pattern for bullish in ['BULLISH', 'HAMMER', 'MORNING', 'WHITE']):
                colors.append(self.colors['bullish'])
            elif any(bearish in pattern for bearish in ['BEARISH', 'HANGING', 'SHOOTING', 'EVENING', 'BLACK']):
                colors.append(self.colors['bearish'])
            else:
                colors.append(self.colors['neutral'])
        
        fig = go.Figure(data=[
            go.Bar(
                x=patterns,
                y=counts,
                marker_color=colors,
                text=counts,
                textposition='auto'
            )
        ])
        
        fig.update_layout(
            title=title,
            xaxis_title="Pattern Type",
            yaxis_title="Count",
            template="plotly_white",
            height=500
        )
        
        return fig
    
    def create_trend_analysis_chart(self, data: pd.DataFrame, trend_data: Dict,
                                  title: str = "Trend Analysis") -> go.Figure:
        """
        Create comprehensive trend analysis chart
        
        Args:
            data: OHLCV DataFrame
            trend_data: Dictionary with trend analysis results
            title: Chart title
        
        Returns:
            Plotly figure object
        """
        fig = go.Figure()
        
        # Add candlestick chart
        fig.add_trace(go.Candlestick(
            x=data.index if 'Date' not in data.columns else data['Date'],
            open=data['Open'],
            high=data['High'],
            low=data['Low'],
            close=data['Close'],
            name='Price',
            increasing_line_color=self.colors['bullish'],
            decreasing_line_color=self.colors['bearish']
        ))
        
        # Add moving averages if available
        if 'SMA' in data.columns:
            fig.add_trace(go.Scatter(
                x=data.index if 'Date' not in data.columns else data['Date'],
                y=data['SMA'],
                mode='lines',
                name='SMA',
                line=dict(color='blue', width=2)
            ))
        
        if 'EMA' in data.columns:
            fig.add_trace(go.Scatter(
                x=data.index if 'Date' not in data.columns else data['Date'],
                y=data['EMA'],
                mode='lines',
                name='EMA',
                line=dict(color='orange', width=2)
            ))
        
        # Add support and resistance levels
        for level in trend_data.get('support_levels', []):
            fig.add_hline(
                y=level,
                line_dash="dash",
                line_color="green",
                annotation_text=f"Support: {level:.2f}"
            )
        
        for level in trend_data.get('resistance_levels', []):
            fig.add_hline(
                y=level,
                line_dash="dash",
                line_color="red", 
                annotation_text=f"Resistance: {level:.2f}"
            )
        
        # Add trendlines
        for trendline in trend_data.get('support_trendlines', [])[:2]:
            x_vals = [trendline['start_index'], trendline['end_index']]
            y_vals = [trendline['start_price'], trendline['end_price']]
            fig.add_trace(go.Scatter(
                x=x_vals,
                y=y_vals,
                mode='lines',
                line=dict(color='green', width=3, dash='dash'),
                name=f"Support Trendline",
                showlegend=True
            ))
        
        for trendline in trend_data.get('resistance_trendlines', [])[:2]:
            x_vals = [trendline['start_index'], trendline['end_index']]
            y_vals = [trendline['start_price'], trendline['end_price']]
            fig.add_trace(go.Scatter(
                x=x_vals,
                y=y_vals,
                mode='lines',
                line=dict(color='red', width=3, dash='dash'),
                name=f"Resistance Trendline",
                showlegend=True
            ))
        
        # Update layout
        fig.update_layout(
            title=f"{title} - {trend_data.get('trend_direction', 'Unknown')} Trend",
            xaxis_title="Date",
            yaxis_title="Price",
            template="plotly_white",
            height=600,
            showlegend=True
        )
        
        # Update x-axis
        fig.update_xaxes(rangeslider_visible=False, type='date')
        
        return fig
    
    def save_chart(self, fig: go.Figure, filename: str, format: str = 'html') -> None:
        """
        Save chart to file
        
        Args:
            fig: Plotly figure object
            filename: Output filename
            format: Output format ('html', 'png', 'pdf', 'svg')
        """
        if format == 'html':
            fig.write_html(filename)
        elif format == 'png':
            fig.write_image(filename, width=1200, height=800)
        elif format == 'pdf':
            fig.write_image(filename, width=1200, height=800)
        elif format == 'svg':
            fig.write_image(filename, width=1200, height=800)
        else:
            raise ValueError(f"Unsupported format: {format}")

# Example usage and testing
if __name__ == "__main__":
    # Create sample data for testing
    dates = pd.date_range('2024-01-01', periods=100, freq='D')
    np.random.seed(42)
    
    # Generate sample OHLCV data
    base_price = 100
    trend = 0.05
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
    
    # Test chart creation
    visualizer = ChartVisualizer()
    
    print("Creating sample charts...")
    
    # Create candlestick chart
    candlestick_fig = visualizer.create_candlestick_chart(sample_data, "Sample Candlestick Chart")
    print("Candlestick chart created")
    
    # Create volume chart
    volume_fig = visualizer.create_volume_chart(sample_data, "Sample Volume Analysis")
    print("Volume chart created")
    
    # Save charts
    visualizer.save_chart(candlestick_fig, "sample_candlestick.html")
    visualizer.save_chart(volume_fig, "sample_volume.html")
    print("Charts saved to HTML files")
