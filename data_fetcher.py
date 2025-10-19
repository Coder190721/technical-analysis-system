"""
Data fetching module for multiple markets (USA, UK, EU, India)
Supports stocks and commodities with different data sources
"""

import yfinance as yf
import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Tuple
import warnings
import time
import random
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
warnings.filterwarnings('ignore')

class MarketDataFetcher:
    """Fetches market data for different regions and asset types"""
    
    def __init__(self):
        self.market_configs = {
            'USA': {
                'suffix': '',
                'currency': 'USD',
                'timezone': 'America/New_York'
            },
            'UK': {
                'suffix': '.L',
                'currency': 'GBP', 
                'timezone': 'Europe/London'
            },
            'EU': {
                'suffix': '.PA',  # Paris exchange
                'currency': 'EUR',
                'timezone': 'Europe/Paris'
            },
            'India': {
                'suffix': '.NS',
                'currency': 'INR',
                'timezone': 'Asia/Kolkata'
            }
        }
        
        # Rate limiting configuration
        self.last_request_time = 0
        self.min_request_interval = 1.0  # Minimum 1 second between requests
        self.max_retries = 3
        self.retry_delay = 2.0
        
        # Popular commodities
        self.commodities = {
            'GOLD': 'GC=F',
            'SILVER': 'SI=F', 
            'OIL': 'CL=F',
            'NATURAL_GAS': 'NG=F',
            'COPPER': 'HG=F',
            'WHEAT': 'ZW=F',
            'CORN': 'ZC=F',
            'SOYBEAN': 'ZS=F'
        }
    
    def _rate_limit(self):
        """Implement rate limiting to avoid API throttling"""
        current_time = time.time()
        time_since_last_request = current_time - self.last_request_time
        
        if time_since_last_request < self.min_request_interval:
            sleep_time = self.min_request_interval - time_since_last_request
            time.sleep(sleep_time)
        
        self.last_request_time = time.time()
    
    def _fetch_with_retry(self, ticker_symbol: str, period: str) -> pd.DataFrame:
        """Fetch data with retry logic and rate limiting"""
        for attempt in range(self.max_retries):
            try:
                self._rate_limit()
                
                ticker = yf.Ticker(ticker_symbol)
                data = ticker.history(period=period)
                
                if data.empty:
                    if attempt < self.max_retries - 1:
                        print(f"Empty data, retrying in {self.retry_delay} seconds...")
                        time.sleep(self.retry_delay)
                        continue
                    else:
                        raise ValueError(f"No data found for {ticker_symbol}")
                
                return data
                
            except Exception as e:
                error_msg = str(e).lower()
                if any(keyword in error_msg for keyword in ['rate limit', 'too many requests', '429']):
                    if attempt < self.max_retries - 1:
                        wait_time = self.retry_delay * (2 ** attempt) + random.uniform(0, 1)
                        print(f"Rate limited, waiting {wait_time:.1f} seconds before retry {attempt + 1}/{self.max_retries}")
                        time.sleep(wait_time)
                        continue
                    else:
                        raise Exception(f"Rate limited after {self.max_retries} attempts")
                else:
                    raise e
        
        return pd.DataFrame()
    
    def get_stock_data(self, symbol: str, market: str, period: str = '1y') -> pd.DataFrame:
        """
        Fetch stock data for a specific symbol and market
        
        Args:
            symbol: Stock symbol (e.g., 'AAPL', 'TSLA')
            market: Market region ('USA', 'UK', 'EU', 'India')
            period: Data period ('1y', '2y', '5y', 'max')
        
        Returns:
            DataFrame with OHLCV data
        """
        try:
            if market == 'USA':
                ticker_symbol = symbol
            else:
                ticker_symbol = f"{symbol}{self.market_configs[market]['suffix']}"
            
            data = self._fetch_with_retry(ticker_symbol, period)
            
            if data.empty:
                raise ValueError(f"No data found for {symbol} in {market}")
            
            # Add market info
            data['Market'] = market
            data['Symbol'] = symbol
            data['Currency'] = self.market_configs[market]['currency']
            
            return data
            
        except Exception as e:
            print(f"Error fetching data for {symbol} in {market}: {str(e)}")
            return pd.DataFrame()
    
    def get_commodity_data(self, commodity: str, period: str = '1y') -> pd.DataFrame:
        """
        Fetch commodity data
        
        Args:
            commodity: Commodity name (e.g., 'GOLD', 'OIL')
            period: Data period
        
        Returns:
            DataFrame with OHLCV data
        """
        try:
            if commodity not in self.commodities:
                raise ValueError(f"Commodity {commodity} not supported")
            
            ticker_symbol = self.commodities[commodity]
            data = self._fetch_with_retry(ticker_symbol, period)
            
            if data.empty:
                raise ValueError(f"No data found for {commodity}")
            
            data['Market'] = 'COMMODITY'
            data['Symbol'] = commodity
            data['Currency'] = 'USD'
            
            return data
            
        except Exception as e:
            print(f"Error fetching commodity data for {commodity}: {str(e)}")
            return pd.DataFrame()
    
    def get_multiple_stocks(self, symbols: List[str], market: str, period: str = '1y') -> Dict[str, pd.DataFrame]:
        """
        Fetch data for multiple stocks in a market
        
        Args:
            symbols: List of stock symbols
            market: Market region
            period: Data period
        
        Returns:
            Dictionary with symbol as key and DataFrame as value
        """
        data_dict = {}
        for i, symbol in enumerate(symbols):
            print(f"Fetching data for {symbol} ({i+1}/{len(symbols)})...")
            data = self.get_stock_data(symbol, market, period)
            if not data.empty:
                data_dict[symbol] = data
            else:
                print(f"No data found for {symbol}")
            
            # Add extra delay between multiple requests
            if i < len(symbols) - 1:
                time.sleep(0.5)
        
        return data_dict
    
    def get_market_indices(self, period: str = '1y') -> Dict[str, pd.DataFrame]:
        """
        Fetch major market indices
        
        Returns:
            Dictionary with index names and data
        """
        indices = {
            'S&P500': '^GSPC',
            'NASDAQ': '^IXIC', 
            'DOW': '^DJI',
            'FTSE100': '^FTSE',
            'DAX': '^GDAXI',
            'NIFTY50': '^NSEI',
            'SENSEX': '^BSESN'
        }
        
        data_dict = {}
        for name, ticker in indices.items():
            try:
                ticker_obj = yf.Ticker(ticker)
                data = ticker_obj.history(period=period)
                if not data.empty:
                    data['Market'] = 'INDEX'
                    data['Symbol'] = name
                    data['Currency'] = 'USD' if 'S&P' in name or 'NASDAQ' in name or 'DOW' in name else 'Local'
                    data_dict[name] = data
            except Exception as e:
                print(f"Error fetching {name}: {str(e)}")
        
        return data_dict

# Example usage and testing
if __name__ == "__main__":
    fetcher = MarketDataFetcher()
    
    # Test fetching data
    print("Testing data fetching...")
    
    # USA stocks
    aapl_data = fetcher.get_stock_data('AAPL', 'USA', '6mo')
    print(f"AAPL data shape: {aapl_data.shape}")
    
    # UK stocks  
    tesla_uk = fetcher.get_stock_data('TSLA', 'UK', '6mo')
    print(f"TSLA UK data shape: {tesla_uk.shape}")
    
    # Commodities
    gold_data = fetcher.get_commodity_data('GOLD', '6mo')
    print(f"Gold data shape: {gold_data.shape}")
    
    # Market indices
    indices = fetcher.get_market_indices('6mo')
    print(f"Available indices: {list(indices.keys())}")
