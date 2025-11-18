import io
import requests
import streamlit as st
import pandas as pd
from state import get_state
from components import equity_chart

API = "http://127.0.0.1:8000"

st.set_page_config(page_title="Algo Lab", layout="wide")
st.title("Algo Trading Web App — Streamlit + FastAPI")
state = get_state()

TAB_DATA, TAB_STRAT, TAB_CMP, TAB_AI = st.tabs(["Data","Strategies","Compare","AI Recommender"]) 

with TAB_DATA:
    st.subheader("Load Data (CSV or Alpaca)")
    st.caption("Load historical price data either by uploading a CSV file or fetching from Alpaca Markets API")
    src = st.radio("Source", ["CSV","Alpaca"], horizontal=True)
    horizon = st.selectbox(
        "Horizon", 
        ["5y","3y","1y","6m","3m","1m","1w","1d"], 
        index=2,
        help="How far back in time to fetch data. 5y = 5 years, 1y = 1 year, 6m = 6 months, etc. Note: Recent data (last few days) may require a paid Alpaca subscription."
    )
    if src == "CSV":
        f = st.file_uploader("Upload CSV with columns timestamp, open, high, low, close, volume", type=["csv"])
        if f and st.button("Load CSV"):
            files = {"file": (f.name, f.getvalue(), "text/csv")}
            r = requests.post(f"{API}/data/upload-csv", files=files)
            st.toast("CSV uploaded" if r.ok else r.text)
            if r.ok:
                state['dataset_id'] = r.json()['dataset_id']
    else:
        c1,c2,c3 = st.columns(3)
        with c1:
            sym = st.text_input("Symbol", "AAPL", help="Stock ticker symbol (e.g., AAPL for Apple, MSFT for Microsoft)")
        with c2:
            tf = st.selectbox(
                "Timeframe", 
                ["1D","1Min","5Min","15Min"], 
                index=0,
                help="Data granularity: 1D = daily bars, 1Min = 1-minute bars, 5Min = 5-minute bars, 15Min = 15-minute bars. Note: Minute-level data may have subscription restrictions."
            )
        with c3:
            st.write("")
            st.write("")
        if st.button("Fetch from Alpaca"):
            payload = {"source":"alpaca","symbol":sym,"timeframe":tf,"horizon":horizon}
            r = requests.post(f"{API}/data/alpaca/pull", json=payload)
            if r.ok:
                state['dataset_id'] = r.json()['dataset_id']
                st.success(f"Loaded {sym} ({tf}, {horizon})")
            else:
                st.error(r.text)
    if state['dataset_id']:
        st.info(f"Active dataset: {state['dataset_id']}")

with TAB_STRAT:
    st.subheader("Run Backtest")
    if not state['dataset_id']:
        st.warning("Load a dataset first in the Data tab.")
    else:
        # Strategy descriptions
        strategy_descriptions = {
            "sma_crossover": "**SMA Crossover**: Buys when a short-term moving average crosses above a long-term moving average (bullish signal). This strategy follows trends by identifying when momentum shifts in favor of upward price movement.",
            "momentum_ts": "**Momentum Time Series**: Buys when the stock's return over a lookback period exceeds a threshold. This strategy capitalizes on stocks that are gaining strong upward momentum.",
            "breakout_bb": "**Breakout (Bollinger Bands)**: Buys when price breaks above the upper Bollinger Band, indicating a potential strong upward trend continuation. This strategy aims to catch breakouts from consolidation periods.",
            "bb_reversion": "**Bollinger Band Reversion**: Buys when price touches or falls below the lower Bollinger Band, expecting a bounce back to the mean. This is a mean-reversion strategy that profits from temporary price overselling."
        }
        
        strat = st.selectbox("Strategy", ["sma_crossover","momentum_ts","breakout_bb","bb_reversion"], index=0)
        if strat in strategy_descriptions:
            st.info(strategy_descriptions[strat])
        
        capital = st.number_input("Capital ($)", value=10000, step=1000, help="The total amount of money you're starting with for this backtest")
        exec_when = st.selectbox("Execution", ["next_close","next_open"], index=0, help="When to execute trades: 'next_close' = at the end of the current bar, 'next_open' = at the start of the next bar")
        
        # Params
        params = {"timeframe":"1D"}
        if strat == "sma_crossover":
            st.markdown("#### Strategy Parameters")
            params['short_window'] = st.slider(
                "Short window", 5, 100, 20,
                help="Number of periods for the short-term moving average. Lower values (5-20) react faster to price changes, while higher values (50-100) are smoother and less sensitive to short-term fluctuations."
            )
            params['long_window']  = st.slider(
                "Long window", 20, 300, 100,
                help="Number of periods for the long-term moving average. This creates the baseline trend. Higher values (100-300) capture longer-term trends but react slower to changes."
            )
            params['ma_type']      = st.selectbox(
                "MA Type", ["SMA","EMA"], index=0,
                help="SMA (Simple Moving Average) gives equal weight to all periods. EMA (Exponential Moving Average) gives more weight to recent prices, making it more responsive to recent changes."
            )
        elif strat == "momentum_ts":
            st.markdown("#### Strategy Parameters")
            params['lookback_days'] = st.slider(
                "Lookback days", 10, 252, 63,
                help="How many days to look back to calculate momentum. Lower values (10-30) capture short-term momentum, while higher values (100-252) capture longer-term trends. 63 days ≈ 3 months of trading."
            )
            params['threshold']     = st.number_input(
                "Return threshold (e.g., 0.02)", value=0.0,
                help="Minimum return percentage (as decimal) required to trigger a buy. 0.02 = 2%. Higher thresholds (0.05-0.10) are more selective and only buy strong momentum, while 0.0 buys any positive momentum."
            )
        elif strat == "breakout_bb":
            st.markdown("#### Strategy Parameters")
            params['lookback'] = st.slider(
                "Lookback", 10, 60, 20,
                help="Number of periods used to calculate the Bollinger Band baseline. This determines how 'normal' price movement is defined. Lower values (10-20) are more sensitive, higher values (40-60) are more stable."
            )
            params['num_std']  = st.slider(
                "StdDev", 1.0, 3.0, 2.0,
                help="Number of standard deviations for the upper band. Lower values (1.0-1.5) trigger more often but may have false breakouts. Higher values (2.5-3.0) trigger less often but catch stronger, more reliable breakouts."
            )
        elif strat == "bb_reversion":
            st.markdown("#### Strategy Parameters")
            params['lookback'] = st.slider(
                "Lookback", 10, 40, 20,
                help="Number of periods used to calculate the Bollinger Band baseline. This determines the mean price level. Lower values (10-15) adapt quickly, higher values (30-40) are more stable but slower to adapt."
            )
            params['num_std']  = st.slider(
                "StdDev", 1.5, 3.0, 2.0,
                help="Number of standard deviations for the lower band. Lower values (1.5-2.0) buy more often when price dips slightly. Higher values (2.5-3.0) only buy during more extreme overselling, potentially catching better entry points."
            )
        if st.button("Run Backtest"):
            spec = {"name": strat, "params": params, "capital": capital, "execution": exec_when}
            r = requests.post(f"{API}/backtest/run", params={"dataset_id": state['dataset_id']}, json=spec)
            if r.ok:
                data = r.json()
                m = data['metrics']
                st.markdown("#### Backtest Results")
                st.metric("Total Return", f"{m['total_return']*100:.2f}%")
                st.caption("Total percentage return over the entire backtest period")
                c1,c2,c3 = st.columns(3)
                with c1:
                    st.metric("CAGR", f"{m['cagr']*100:.2f}%")
                    st.caption("Compound Annual Growth Rate - average annual return if compounded")
                with c2:
                    st.metric("Sharpe", f"{m['sharpe']:.2f}")
                    st.caption("Risk-adjusted return. >1 is good, >2 is excellent")
                with c3:
                    st.metric("Max DD", f"{m['max_drawdown']*100:.2f}%")
                    st.caption("Maximum Drawdown - worst peak-to-trough loss")
                eq = pd.DataFrame({
                    'timestamp': pd.to_datetime(data['equity']['timestamp']),
                    'equity': data['equity']['equity']
                })
                st.plotly_chart(equity_chart(eq), use_container_width=True)
            else:
                st.error(r.text)

with TAB_CMP:
    st.subheader("Compare Strategies")
    if not state['dataset_id']:
        st.warning("Load a dataset first.")
    else:
        st.write("Configure up to 3 strategies with different parameters, then compare their performance side-by-side.")
        specs = []
        with st.form("cmp_form"):
            cols = st.columns(3)
            for i in range(3):
                with cols[i]:
                    st.markdown(f"**Strategy {i+1}**")
                    sname = st.selectbox(
                        f"strategy_{i}", 
                        ["sma_crossover","momentum_ts","breakout_bb","bb_reversion"], 
                        key=f"s{i}",
                        help="Select the trading strategy to test"
                    )
                    params = {"timeframe":"1D"}
                    if sname=="sma_crossover":
                        params['short_window'] = st.slider(
                            f"Short window", 5,100,20, key=f"short_{i}",
                            help="Periods for short-term moving average. Lower = faster reaction to price changes."
                        )
                        params['long_window']  = st.slider(
                            f"Long window", 20,300,100, key=f"long_{i}",
                            help="Periods for long-term moving average. Higher = captures longer-term trends."
                        )
                        params['ma_type']      = st.selectbox(
                            f"MA Type", ["SMA","EMA"], index=0, key=f"ma_{i}",
                            help="SMA = equal weight to all periods. EMA = more weight to recent prices."
                        )
                    elif sname=="momentum_ts":
                        params['lookback_days'] = st.slider(
                            f"Lookback days", 10,252,63, key=f"lb_{i}",
                            help="Days to calculate momentum. Lower = short-term momentum, Higher = long-term trend."
                        )
                        params['threshold']     = st.number_input(
                            f"Return threshold", value=0.0, key=f"thr_{i}",
                            help="Minimum return (as decimal) to trigger buy. 0.02 = 2% minimum gain required."
                        )
                    elif sname=="breakout_bb":
                        params['lookback'] = st.slider(
                            f"Lookback", 10,60,20, key=f"lbB_{i}",
                            help="Periods to calculate Bollinger Bands. Lower = more sensitive, Higher = more stable."
                        )
                        params['num_std']  = st.slider(
                            f"StdDev", 1.0,3.0,2.0, key=f"ns_{i}",
                            help="Standard deviations for upper band. Lower = more signals, Higher = stronger breakouts only."
                        )
                    elif sname=="bb_reversion":
                        params['lookback'] = st.slider(
                            f"Lookback", 10,40,20, key=f"lbR_{i}",
                            help="Periods to calculate Bollinger Bands. Lower = adapts quickly, Higher = more stable baseline."
                        )
                        params['num_std']  = st.slider(
                            f"StdDev", 1.5,3.0,2.0, key=f"nsR_{i}",
                            help="Standard deviations for lower band. Lower = buys on small dips, Higher = only extreme overselling."
                        )
                    specs.append({"name": sname, "params": params, "capital": 10000.0, "execution": "next_close"})
            submitted = st.form_submit_button("Compare Strategies")
        if submitted:
            payload = {"dataset_id": state['dataset_id'], "strategies": specs}
            r = requests.post(f"{API}/compare", json=payload)
            if r.ok:
                table = pd.DataFrame(r.json()['table'])
                st.dataframe(table)
            else:
                st.error(r.text)

with TAB_AI:
    st.subheader("AI Strategy Recommender (Groq — llama-3.1-8b-instant)")
    st.caption("Get AI-powered strategy recommendations tailored to your risk profile and expected returns")
    capital = st.number_input(
        "Capital ($)", 
        1000, step=500, value=10000,
        help="The amount of money you plan to invest. This helps the AI recommend appropriate position sizing."
    )
    risk = st.selectbox(
        "Risk appetite", 
        ["low","medium","high"], 
        index=1,
        help="Your risk tolerance: Low = conservative strategies with lower volatility, Medium = balanced approach, High = aggressive strategies with higher potential returns but more risk"
    )
    exp = st.number_input(
        "Expected annual return (e.g., 0.12)", 
        value=0.12, step=0.01,
        help="Your target annual return as a decimal. 0.12 = 12% annual return. This helps the AI select strategies that match your goals."
    )
    use_loaded = st.checkbox("Use loaded dataset", value=True)
    symbol = None
    tf = "1D"
    horizon_ai = "1y"
    if not use_loaded:
        symbol = st.text_input("Symbol", "AAPL")
        tf = st.selectbox("Timeframe", ["1D","1Min","5Min","15Min"], index=0)
        horizon_ai = st.selectbox("Horizon", ["5y","3y","1y","6m","3m","1m","1w","1d"], index=2)
    if st.button("Get Recommendation"):
        payload = {
            "dataset_id": state['dataset_id'] if use_loaded else None,
            "symbol": symbol,
            "timeframe": tf,
            "horizon": horizon_ai,
            "capital": capital,
            "risk": risk,
            "expected_return": exp
        }
        r = requests.post(f"{API}/ai/recommend", json=payload)
        if r.ok:
            data = r.json()
            # Display only the detailed paragraph explanation
            st.markdown("### AI Strategy Recommendation")
            st.markdown("---")
            st.markdown(data['paragraph'])
        else:
            st.error(r.text)
