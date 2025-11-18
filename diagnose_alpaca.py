"""
Comprehensive Alpaca API Diagnostic Script
Tests API keys, permissions, and account status
"""
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta

# Load environment variables
load_dotenv()

# Get API keys
API_KEY = os.getenv("ALPACA_API_KEY_ID", "")
SECRET_KEY = os.getenv("ALPACA_API_SECRET_KEY", "")

# Fallback to provided keys if env vars are empty
if not API_KEY or not SECRET_KEY:
    print("[WARNING] No API keys found in .env file, using provided keys for testing")
    API_KEY = "PKUI35B7NEO7QL2QNS66NJUVNI"
    SECRET_KEY = "4tt7qC1o71y1pveAyyGr8pjEfv3mwBhvc4baAVEu4MuE"

def test_trading_api():
    """Test Trading API to check account access"""
    print("\n" + "=" * 60)
    print("TEST 1: Trading API (Account Access)")
    print("=" * 60)
    try:
        from alpaca.trading.client import TradingClient
        
        client = TradingClient(API_KEY, SECRET_KEY, paper=True)
        account = client.get_account()
        
        print("[SUCCESS] Trading API connection works!")
        print(f"  Account Status: {account.status}")
        print(f"  Buying Power: ${float(account.buying_power):,.2f}")
        print(f"  Cash: ${float(account.cash):,.2f}")
        print(f"  Portfolio Value: ${float(account.portfolio_value):,.2f}")
        return True
    except Exception as e:
        print(f"[FAILED] Trading API Error: {type(e).__name__}")
        print(f"  Error: {str(e)}")
        if "401" in str(e) or "Unauthorized" in str(e):
            print("  -> This indicates INVALID API KEYS or AUTHENTICATION FAILURE")
        return False

def test_historical_data_old():
    """Test Historical Data API with old data (should work with free tier)"""
    print("\n" + "=" * 60)
    print("TEST 2: Historical Data API (Old Data - Jan 2023)")
    print("=" * 60)
    try:
        from alpaca.data.historical import StockHistoricalDataClient
        from alpaca.data.requests import StockBarsRequest
        from alpaca.data.timeframe import TimeFrame
        
        client = StockHistoricalDataClient(API_KEY, SECRET_KEY)
        
        # Use old data that should work with free tier
        request_params = StockBarsRequest(
            symbol_or_symbols=["AAPL"],
            timeframe=TimeFrame.Day,
            start=datetime(2023, 1, 1),
            end=datetime(2023, 1, 31)
        )
        
        bars = client.get_stock_bars(request_params)
        
        if bars and bars.data and "AAPL" in bars.data:
            aapl_bars = bars.data["AAPL"]
            print(f"[SUCCESS] Fetched {len(aapl_bars)} bars for AAPL (Jan 2023)")
            print(f"  First bar: {aapl_bars[0].timestamp} - Close: ${aapl_bars[0].close:.2f}")
            print(f"  Last bar: {aapl_bars[-1].timestamp} - Close: ${aapl_bars[-1].close:.2f}")
            return True
        else:
            print("[FAILED] No data returned")
            return False
            
    except Exception as e:
        print(f"[FAILED] Historical Data API Error: {type(e).__name__}")
        error_str = str(e)
        print(f"  Error: {error_str}")
        
        if "401" in error_str or "Unauthorized" in error_str:
            print("  -> AUTHENTICATION FAILURE: Invalid API keys")
        elif "403" in error_str or "Forbidden" in error_str:
            print("  -> PERMISSION DENIED: API keys may not have data access")
        elif "subscription" in error_str.lower():
            print("  -> SUBSCRIPTION LIMITATION: Account doesn't have data access")
        else:
            print("  -> Unknown error - check API key permissions in Alpaca dashboard")
        return False

def test_historical_data_recent():
    """Test Historical Data API with recent data (may require subscription)"""
    print("\n" + "=" * 60)
    print("TEST 3: Historical Data API (Recent Data - Last 5 Days)")
    print("=" * 60)
    try:
        from alpaca.data.historical import StockHistoricalDataClient
        from alpaca.data.requests import StockBarsRequest
        from alpaca.data.timeframe import TimeFrame
        
        client = StockHistoricalDataClient(API_KEY, SECRET_KEY)
        
        end_date = datetime.now()
        start_date = end_date - timedelta(days=5)
        
        request_params = StockBarsRequest(
            symbol_or_symbols=["AAPL"],
            timeframe=TimeFrame.Day,
            start=start_date,
            end=end_date
        )
        
        bars = client.get_stock_bars(request_params)
        
        if bars and bars.data and "AAPL" in bars.data:
            aapl_bars = bars.data["AAPL"]
            print(f"[SUCCESS] Fetched {len(aapl_bars)} recent bars for AAPL")
            return True
        else:
            print("[FAILED] No recent data returned")
            return False
            
    except Exception as e:
        error_str = str(e)
        if "403" in error_str or "subscription" in error_str.lower():
            print("[EXPECTED] Recent data requires subscription")
            print(f"  Error: {error_str}")
            print("  -> This is normal for free tier accounts")
            return None  # Not a failure, just a limitation
        else:
            print(f"[FAILED] Error: {type(e).__name__}")
            print(f"  Error: {error_str}")
            return False

def check_api_key_format():
    """Check if API keys have correct format"""
    print("\n" + "=" * 60)
    print("API KEY VALIDATION")
    print("=" * 60)
    
    print(f"API Key ID: {API_KEY[:10]}...{API_KEY[-4:] if len(API_KEY) > 14 else '***'}")
    print(f"  Length: {len(API_KEY)} characters")
    print(f"  Starts with 'PK': {API_KEY.startswith('PK')}")
    
    print(f"Secret Key: {'*' * 20}...{SECRET_KEY[-4:] if len(SECRET_KEY) > 4 else '***'}")
    print(f"  Length: {len(SECRET_KEY)} characters")
    
    issues = []
    if not API_KEY.startswith("PK"):
        issues.append("API Key should start with 'PK'")
    if len(API_KEY) < 20:
        issues.append("API Key seems too short")
    if len(SECRET_KEY) < 20:
        issues.append("Secret Key seems too short")
    
    if issues:
        print("\n[WARNING] Potential issues:")
        for issue in issues:
            print(f"  - {issue}")
    else:
        print("\n[OK] API key format looks correct")
    
    return len(issues) == 0

def main():
    print("=" * 60)
    print("ALPACA API DIAGNOSTIC TOOL")
    print("=" * 60)
    print(f"\nTesting with API Key: {API_KEY[:10]}...{API_KEY[-4:] if len(API_KEY) > 14 else '***'}")
    
    # Check key format
    format_ok = check_api_key_format()
    
    # Test Trading API (checks authentication)
    trading_ok = test_trading_api()
    
    # Test Historical Data with old data
    historical_old_ok = test_historical_data_old()
    
    # Test Historical Data with recent data
    historical_recent_ok = test_historical_data_recent()
    
    # Summary
    print("\n" + "=" * 60)
    print("DIAGNOSTIC SUMMARY")
    print("=" * 60)
    
    if not trading_ok:
        print("\n[CRITICAL] Trading API failed - API keys are INVALID or AUTHENTICATION FAILED")
        print("  Action: Check your API keys in Alpaca dashboard")
        print("  - Go to https://app.alpaca.markets/paper/dashboard/overview")
        print("  - Navigate to API Keys section")
        print("  - Verify your keys match what's in your .env file")
        return
    
    if not historical_old_ok:
        print("\n[CRITICAL] Historical Data API failed even with old data")
        print("  Possible causes:")
        print("  1. API keys don't have 'Data' permissions enabled")
        print("  2. Account is restricted or suspended")
        print("  3. Network/firewall blocking Alpaca API")
        print("\n  Action:")
        print("  - Check API key permissions in Alpaca dashboard")
        print("  - Ensure 'Data' access is enabled for your API keys")
        return
    
    print("\n[SUCCESS] API keys are VALID and working!")
    print("  - Authentication: OK")
    print("  - Historical data access: OK")
    
    if historical_recent_ok is None:
        print("  - Recent data: Requires subscription (normal for free tier)")
        print("\n  Recommendation: Use historical data with horizons like 1y, 3y, 5y")
    elif historical_recent_ok:
        print("  - Recent data: OK (you have subscription access)")
    
    print("\nYour setup is ready to use!")

if __name__ == "__main__":
    main()

