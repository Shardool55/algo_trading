"""
Test script to verify Alpaca API connection
Run this to check if your API keys are working correctly
"""
import os
from dotenv import load_dotenv
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest
from alpaca.data.timeframe import TimeFrame
from datetime import datetime, timedelta

# Load environment variables
load_dotenv()

# Get API keys from environment or use provided keys for testing
API_KEY = os.getenv("ALPACA_API_KEY_ID", "PKUI35B7NEO7QL2QNS66NJUVNI")
SECRET_KEY = os.getenv("ALPACA_API_SECRET_KEY", "4tt7qC1o71y1pveAyyGr8pjEfv3mwBhvc4baAVEu4MuE")

def test_alpaca_connection():
    """Test connection to Alpaca Markets API"""
    print("=" * 60)
    print("Testing Alpaca API Connection")
    print("=" * 60)
    print(f"API Key: {API_KEY[:10]}...{API_KEY[-4:] if len(API_KEY) > 14 else '***'}")
    print(f"Secret Key: {'*' * 20}...{SECRET_KEY[-4:] if len(SECRET_KEY) > 4 else '***'}")
    print()
    
    try:
        # Initialize the client
        print("1. Initializing Alpaca client...")
        client = StockHistoricalDataClient(API_KEY, SECRET_KEY)
        print("   [OK] Client initialized successfully")
        
        # Test with a simple request - get last 5 days of AAPL data
        print("\n2. Fetching test data (AAPL, last 5 days)...")
        end_date = datetime.now()
        start_date = end_date - timedelta(days=5)
        
        request_params = StockBarsRequest(
            symbol_or_symbols=["AAPL"],
            timeframe=TimeFrame.Day,
            start=start_date,
            end=end_date
        )
        
        bars = client.get_stock_bars(request_params)
        
        if bars and "AAPL" in bars:
            aapl_bars = bars["AAPL"]
            print(f"   [OK] Successfully fetched {len(aapl_bars)} bars")
            print("\n3. Sample data:")
            for i, bar in enumerate(aapl_bars[:3]):  # Show first 3 bars
                print(f"   Bar {i+1}:")
                print(f"     Timestamp: {bar.timestamp}")
                print(f"     Open: ${bar.open:.2f}")
                print(f"     High: ${bar.high:.2f}")
                print(f"     Low: ${bar.low:.2f}")
                print(f"     Close: ${bar.close:.2f}")
                print(f"     Volume: {bar.volume:,}")
                print()
            
            print("=" * 60)
            print("[SUCCESS] CONNECTION SUCCESSFUL!")
            print("=" * 60)
            print("\nYour Alpaca API keys are working correctly.")
            print("You can now use the application to fetch stock data.")
            return True
        else:
            print("   [ERROR] No data returned")
            return False
            
    except Exception as e:
        print(f"\n[ERROR] {type(e).__name__}")
        print(f"   {str(e)}")
        print("\n" + "=" * 60)
        print("[FAILED] CONNECTION FAILED")
        print("=" * 60)
        print("\nPossible issues:")
        print("1. Invalid API keys - check your Alpaca dashboard")
        print("2. API keys don't have data access permissions")
        print("3. Network connectivity issues")
        print("4. Alpaca API service is temporarily unavailable")
        return False

if __name__ == "__main__":
    test_alpaca_connection()

