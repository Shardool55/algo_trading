# Algorithmic Trading Web Application
## Comprehensive System Documentation

---

## Abstract

This document provides a comprehensive analysis and documentation of an Algorithmic Trading Web Application built using Python, FastAPI, and Streamlit. The application enables users to backtest quantitative trading strategies, compare multiple strategies side-by-side, and receive AI-powered strategy recommendations. The system integrates with Alpaca Markets API for real-time and historical market data, supports multiple trading strategies including trend-following and mean-reversion approaches, and provides detailed performance metrics through interactive visualizations. The application is designed as a localhost-only tool for single-user algorithmic trading research and strategy development, featuring a modern web interface, RESTful API architecture, and intelligent recommendation system powered by Groq's Llama-3.1-8b-instant model.

**Keywords:** Algorithmic Trading, Backtesting, Quantitative Finance, FastAPI, Streamlit, Machine Learning, Financial Data Analysis

---

## Table of Contents

1. Introduction
   - 1.1. Scope of the Work
   - 1.2. Product Scenarios

2. Requirement Analysis
   - 2.1. Functional Requirements
   - 2.2. Non-functional Requirements
   - 2.3. Use Case Scenarios
   - 2.4. Other Software Engineering Methodologies

3. System Design
   - 3.1. Design Goals
   - 3.2. System Architecture
   - 3.3. Detailed Design Methodologies

4. Conclusion

---

## List of Figures

- Figure 1: System Architecture Diagram
- Figure 2: Data Flow Diagram
- Figure 3: Strategy Execution Flow
- Figure 4: AI Recommendation Pipeline

---

## List of Tables

- Table 1: Functional Requirements Matrix
- Table 2: Supported Trading Strategies
- Table 3: Performance Metrics Definitions
- Table 4: API Endpoints Summary
- Table 5: Data Format Specifications

---

## 1. Introduction

### 1.1. Scope of the Work

The Algorithmic Trading Web Application is a comprehensive platform designed for quantitative trading strategy development, testing, and analysis. The scope encompasses:

**Primary Objectives:**
- Provide a user-friendly web interface for algorithmic trading strategy backtesting
- Support multiple quantitative trading strategies (trend-following and mean-reversion)
- Enable side-by-side comparison of different trading strategies
- Offer AI-powered strategy recommendations based on market data analysis
- Integrate with external financial data providers (Alpaca Markets)
- Generate comprehensive performance metrics and visualizations

**Technical Scope:**
- **Frontend:** Streamlit-based web application with interactive UI components
- **Backend:** FastAPI RESTful API service with asynchronous request handling
- **Data Management:** Local Parquet-based data storage and caching system
- **External Integrations:** Alpaca Markets API (market data), Groq API (AI recommendations)
- **Strategy Engine:** Modular strategy implementation with extensible architecture
- **Backtesting Engine:** Performance calculation and equity curve generation

**Limitations:**
- Localhost-only deployment (single-user application)
- Paper trading only (no live trading execution)
- US equities market focus
- No commission or slippage modeling in backtests
- Free-tier Alpaca account limitations (historical data access restrictions)

**Target Users:**
- Individual quantitative traders and researchers
- Algorithmic trading strategy developers
- Financial data analysts
- Students learning quantitative finance
- Trading strategy enthusiasts

### 1.2. Product Scenarios

#### Scenario 1: Strategy Development and Testing
A quantitative trader wants to develop and test a new moving average crossover strategy. They:
1. Load historical stock data (AAPL) for the past year using Alpaca API
2. Configure SMA Crossover strategy with short window=20 and long window=100
3. Run backtest with $10,000 initial capital
4. Analyze results: Total Return, CAGR, Sharpe Ratio, Maximum Drawdown
5. View equity curve visualization to understand performance over time
6. Adjust parameters and re-test to optimize strategy

#### Scenario 2: Strategy Comparison
A researcher wants to compare multiple strategies on the same dataset:
1. Load historical data for MSFT (Microsoft) stock
2. Configure three different strategies:
   - Strategy 1: SMA Crossover (20/100 windows)
   - Strategy 2: Momentum Time Series (63-day lookback)
   - Strategy 3: Bollinger Band Breakout (20-period, 2.0 std dev)
3. Execute comparison analysis
4. Review side-by-side performance metrics table
5. Identify best-performing strategy based on Sharpe Ratio and risk metrics

#### Scenario 3: AI-Powered Strategy Recommendation
A new trader wants guidance on which strategy to use:
1. Load dataset for TSLA (Tesla) stock
2. Input preferences: $50,000 capital, medium risk tolerance, 15% expected return
3. Request AI recommendation
4. Receive detailed explanation of recommended strategy with:
   - Strategy rationale and explanation
   - Parameter recommendations
   - Risk profile assessment
   - Expected performance characteristics
5. Use recommendation to configure and test strategy

#### Scenario 4: Custom Data Analysis
A user has proprietary trading data in CSV format:
1. Upload CSV file with columns: timestamp, open, high, low, close, volume
2. System normalizes and validates data format
3. Store data in local cache
4. Use custom dataset for backtesting any available strategy
5. Compare results with market data from Alpaca

#### Scenario 5: Multi-Timeframe Analysis
A day trader wants to test strategies on different timeframes:
1. Fetch 1-minute bar data for SPY (S&P 500 ETF) for 1 month
2. Test breakout strategy on 1-minute timeframe
3. Compare with same strategy on 5-minute and 15-minute timeframes
4. Analyze which timeframe provides best risk-adjusted returns

---

## 2. Requirement Analysis

### 2.1. Functional Requirements

#### FR1: Data Ingestion and Management
- **FR1.1:** System shall support loading historical market data from Alpaca Markets API
  - Support multiple timeframes: Daily (1D), 1-minute, 5-minute, 15-minute bars
  - Support multiple time horizons: 5 years, 3 years, 1 year, 6 months, 3 months, 1 month, 1 week, 1 day
  - Handle API authentication and error management
  - Validate and normalize incoming data format

- **FR1.2:** System shall support CSV file upload for custom datasets
  - Accept CSV files with standard OHLCV (Open, High, Low, Close, Volume) format
  - Support multiple column name variations (case-insensitive, aliases)
  - Validate required columns and data types
  - Store uploaded data in persistent cache

- **FR1.3:** System shall maintain data persistence
  - Store datasets in Parquet format for efficient storage
  - Generate unique dataset identifiers (UUIDs)
  - Support dataset retrieval by ID
  - Maintain data integrity and timestamp indexing

#### FR2: Trading Strategy Implementation
- **FR2.1:** System shall implement SMA Crossover strategy
  - Calculate short-term and long-term moving averages (SMA or EMA)
  - Generate buy signals when short MA crosses above long MA
  - Support configurable window sizes (short: 5-100, long: 20-300)
  - Support both SMA and EMA calculation methods

- **FR2.2:** System shall implement Momentum Time Series strategy
  - Calculate returns over configurable lookback period (10-252 days)
  - Generate buy signals when return exceeds threshold
  - Support configurable return threshold (decimal format)

- **FR2.3:** System shall implement Bollinger Band Breakout strategy
  - Calculate Bollinger Bands (mean ± standard deviations)
  - Generate buy signals when price breaks above upper band
  - Support configurable lookback period (10-60) and standard deviation multiplier (1.0-3.0)

- **FR2.4:** System shall implement Bollinger Band Reversion strategy
  - Calculate Bollinger Bands
  - Generate buy signals when price touches or falls below lower band
  - Support configurable lookback period (10-40) and standard deviation multiplier (1.5-3.0)

- **FR2.5:** System shall support Pairs Trading strategy (basic implementation)
  - Handle two-symbol datasets with MultiIndex columns
  - Calculate spread and z-score
  - Generate long/short positions based on z-score thresholds

#### FR3: Backtesting Engine
- **FR3.1:** System shall execute strategy backtests
  - Apply strategy logic to historical data
  - Simulate position changes over time
  - Support next-bar execution (next_close or next_open)
  - Calculate strategy returns based on position signals

- **FR3.2:** System shall calculate performance metrics
  - Total Return: Percentage gain/loss over entire period
  - CAGR (Compound Annual Growth Rate): Annualized return
  - Sharpe Ratio: Risk-adjusted return metric
  - Annualized Volatility: Standard deviation of returns
  - Maximum Drawdown: Largest peak-to-trough decline

- **FR3.3:** System shall generate equity curves
  - Calculate cumulative equity over time
  - Support visualization of equity progression
  - Handle different timeframes (adjust periods per year accordingly)

#### FR4: Strategy Comparison
- **FR4.1:** System shall support side-by-side strategy comparison
  - Execute multiple strategies on same dataset
  - Generate comparative metrics table
  - Support up to 3 strategies in single comparison
  - Display results in tabular format

#### FR5: AI-Powered Recommendations
- **FR5.1:** System shall analyze market data features
  - Calculate trend strength (R² of linear fit)
  - Determine percentage of time price is above moving average
  - Calculate annualized volatility
  - Compute ATR-like volatility measure
  - Calculate median volume
  - Determine lag-1 autocorrelation

- **FR5.2:** System shall generate strategy recommendations
  - Integrate with Groq API (Llama-3.1-8b-instant model)
  - Consider user preferences (capital, risk tolerance, expected return)
  - Analyze market data characteristics
  - Provide detailed, beginner-friendly explanations
  - Recommend optimal strategy parameters
  - Suggest alternative strategies

#### FR6: User Interface
- **FR6.1:** System shall provide data loading interface
  - Support CSV upload with file browser
  - Support Alpaca data fetching with symbol input
  - Display active dataset information
  - Provide helpful tooltips and explanations

- **FR6.2:** System shall provide strategy configuration interface
  - Display strategy descriptions
  - Provide parameter sliders and inputs with help text
  - Support capital and execution mode selection
  - Display backtest results with metrics and charts

- **FR6.3:** System shall provide comparison interface
  - Support multiple strategy configurations
  - Display comparative results table
  - Organize strategies in column layout

- **FR6.4:** System shall provide AI recommendation interface
  - Accept user preferences (capital, risk, expected return)
  - Display detailed recommendation paragraph
  - Support both loaded datasets and direct symbol fetching

### 2.2. Non-functional Requirements

#### NFR1: Performance
- **NFR1.1:** Backtest execution shall complete within 5 seconds for datasets up to 5 years of daily data
- **NFR1.2:** Data ingestion from Alpaca API shall complete within 30 seconds for standard requests
- **NFR1.3:** AI recommendation generation shall complete within 60 seconds
- **NFR1.4:** UI shall respond to user interactions within 1 second

#### NFR2: Reliability
- **NFR2.1:** System shall handle API failures gracefully with informative error messages
- **NFR2.2:** System shall validate all user inputs and provide clear error feedback
- **NFR2.3:** System shall maintain data integrity during storage and retrieval
- **NFR2.4:** System shall handle missing or invalid data gracefully

#### NFR3: Usability
- **NFR3.1:** Interface shall be intuitive for users with basic trading knowledge
- **NFR3.2:** All parameters shall have explanatory tooltips
- **NFR3.3:** Strategies shall have brief descriptions
- **NFR3.4:** Error messages shall be clear and actionable
- **NFR3.5:** Metrics shall have explanatory captions

#### NFR4: Security
- **NFR4.1:** API keys shall be stored in environment variables, not in code
- **NFR4.2:** System shall validate API credentials before making requests
- **NFR4.3:** Localhost-only deployment limits external access
- **NFR4.4:** User-uploaded files shall be validated before processing

#### NFR5: Maintainability
- **NFR5.1:** Code shall follow modular architecture with clear separation of concerns
- **NFR5.2:** Strategy implementations shall follow consistent interface (StrategyBase)
- **NFR5.3:** System shall use type hints for better code documentation
- **NFR5.4:** Configuration shall be externalized (environment variables)

#### NFR6: Scalability
- **NFR6.1:** System architecture shall support adding new strategies easily
- **NFR6.2:** Data storage format (Parquet) shall be efficient for large datasets
- **NFR6.3:** API design shall support future feature additions

### 2.3. Use Case Scenarios

#### Use Case 1: Load Market Data from Alpaca
**Actor:** User (Trader/Researcher)  
**Preconditions:** 
- User has valid Alpaca API credentials configured
- Backend server is running
- Frontend application is accessible

**Main Flow:**
1. User navigates to Data tab
2. User selects "Alpaca" as data source
3. User enters stock symbol (e.g., "AAPL")
4. User selects timeframe (e.g., "1D" for daily)
5. User selects horizon (e.g., "1y" for 1 year)
6. User clicks "Fetch from Alpaca"
7. System validates API credentials
8. System requests data from Alpaca API
9. System normalizes and stores data
10. System displays success message with dataset ID
11. Dataset becomes active for backtesting

**Alternative Flows:**
- 7a. Invalid API credentials: System displays error message
- 8a. API request fails: System displays specific error (401, 403, network error)
- 8b. No data returned: System displays "No data" error

**Postconditions:**
- Dataset is stored in local cache
- Dataset ID is stored in session state
- User can proceed to strategy testing

#### Use Case 2: Upload Custom CSV Data
**Actor:** User  
**Preconditions:**
- User has CSV file with OHLCV data
- Backend server is running

**Main Flow:**
1. User navigates to Data tab
2. User selects "CSV" as data source
3. User clicks file uploader and selects CSV file
4. User clicks "Load CSV"
5. System reads and parses CSV file
6. System normalizes column names (handles aliases)
7. System validates required columns exist
8. System converts data to standard format
9. System stores data in Parquet format
10. System returns dataset ID
11. System displays success message

**Alternative Flows:**
- 6a. Missing required columns: System displays error listing missing columns
- 6b. Invalid data format: System displays parsing error

**Postconditions:**
- CSV data is stored in local cache
- Dataset is available for backtesting

#### Use Case 3: Run Single Strategy Backtest
**Actor:** User  
**Preconditions:**
- Active dataset is loaded
- User is on Strategies tab

**Main Flow:**
1. User selects strategy from dropdown (e.g., "sma_crossover")
2. System displays strategy description
3. User configures strategy parameters using sliders
4. User sets initial capital (e.g., $10,000)
5. User selects execution mode (next_close/next_open)
6. User clicks "Run Backtest"
7. System loads dataset
8. System instantiates strategy class
9. System calculates position signals for each time period
10. System executes backtest with position signals
11. System calculates performance metrics
12. System generates equity curve
13. System displays results: metrics and chart

**Alternative Flows:**
- 1a. No dataset loaded: System displays warning message
- 9a. Strategy calculation error: System displays error message

**Postconditions:**
- Backtest results are displayed
- User can adjust parameters and re-run

#### Use Case 4: Compare Multiple Strategies
**Actor:** User  
**Preconditions:**
- Active dataset is loaded
- User is on Compare tab

**Main Flow:**
1. User configures Strategy 1 (select strategy, set parameters)
2. User configures Strategy 2 (select strategy, set parameters)
3. User configures Strategy 3 (optional, select strategy, set parameters)
4. User clicks "Compare Strategies"
5. System loads dataset
6. For each strategy:
   - System instantiates strategy class
   - System calculates positions
   - System runs backtest
   - System collects metrics
7. System aggregates results into comparison table
8. System displays side-by-side comparison table

**Postconditions:**
- Comparison results are displayed
- User can identify best-performing strategy

#### Use Case 5: Get AI Strategy Recommendation
**Actor:** User  
**Preconditions:**
- Backend server is running
- Groq API key is configured
- User is on AI Recommender tab

**Main Flow:**
1. User sets capital amount (e.g., $10,000)
2. User selects risk appetite (low/medium/high)
3. User sets expected annual return (e.g., 0.12 for 12%)
4. User selects to use loaded dataset or fetch new data
5. If fetching new: User enters symbol, timeframe, horizon
6. User clicks "Get Recommendation"
7. System loads or fetches dataset
8. System calculates market data features (trend, volatility, etc.)
9. System constructs prompt with features and user preferences
10. System calls Groq API with prompt
11. System receives AI response (paragraph + JSON)
12. System parses response, extracts paragraph and recommendation
13. System filters out JSON introduction text
14. System displays detailed recommendation paragraph

**Alternative Flows:**
- 7a. Dataset empty: System displays error
- 10a. Groq API error: System displays error message
- 12a. Invalid JSON format: System attempts to fix or displays error

**Postconditions:**
- Recommendation is displayed
- User can use recommendation to configure strategy

### 2.4. Other Software Engineering Methodologies

#### 2.4.1. Object-Oriented Design (OOD)
The system employs object-oriented principles:
- **Strategy Pattern:** All trading strategies inherit from `StrategyBase` abstract class, allowing polymorphic strategy execution
- **Encapsulation:** Each module (backtest, strategies, data) encapsulates its functionality
- **Inheritance:** Strategy classes inherit common interface from `StrategyBase`
- **Abstraction:** Strategy interface abstracts implementation details

#### 2.4.2. RESTful API Design
The backend follows REST principles:
- Resource-based URLs (`/data/upload-csv`, `/backtest/run`)
- HTTP methods (POST for actions)
- JSON request/response format
- Stateless operations
- Clear error handling with HTTP status codes

#### 2.4.3. Separation of Concerns
Clear separation between:
- **Presentation Layer:** Streamlit frontend (UI logic)
- **Business Logic Layer:** FastAPI backend (strategy execution, calculations)
- **Data Layer:** Cache module (storage, retrieval)
- **External Integration Layer:** Ingest module (API calls)

#### 2.4.4. Dependency Injection
- Environment variables injected via `deps.py`
- Strategy instances injected into backtest engine
- Configuration externalized from code

#### 2.4.5. Data Validation
- Pydantic models for request validation
- Type hints throughout codebase
- Input sanitization for CSV uploads
- API response validation

#### 2.4.6. Error Handling
- Try-catch blocks for external API calls
- Graceful degradation (fallback values)
- User-friendly error messages
- HTTP exception handling in API

---

## 3. System Design

### 3.1. Design Goals

#### Goal 1: User-Friendly Interface
- **Rationale:** Target users may have varying technical expertise
- **Implementation:** 
  - Streamlit provides intuitive widgets
  - Comprehensive help text and tooltips
  - Clear visual feedback
  - Beginner-friendly AI explanations

#### Goal 2: Modular and Extensible Architecture
- **Rationale:** System should support adding new strategies easily
- **Implementation:**
  - Strategy base class for consistent interface
  - Plugin-like strategy registration
  - Separate modules for each concern
  - Clear interfaces between components

#### Goal 3: Performance and Efficiency
- **Rationale:** Backtests should complete quickly for good UX
- **Implementation:**
  - Parquet format for efficient data storage
  - Vectorized pandas operations
  - Asynchronous API calls where possible
  - Efficient data caching

#### Goal 4: Reliability and Robustness
- **Rationale:** Financial data and calculations require accuracy
- **Implementation:**
  - Comprehensive input validation
  - Error handling at all levels
  - Data integrity checks
  - Graceful API failure handling

#### Goal 5: Educational Value
- **Rationale:** Help users understand algorithmic trading
- **Implementation:**
  - Detailed strategy descriptions
  - Parameter explanations
  - Metric definitions
  - AI-generated educational content

### 3.2. System Architecture

#### 3.2.1. High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    User (Web Browser)                        │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        │ HTTP Requests
                        │
┌───────────────────────▼─────────────────────────────────────┐
│              Streamlit Frontend (Port 8501)                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐     │
│  │Data Tab  │  │Strategy │  │ Compare  │  │AI Recom. │     │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘     │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        │ REST API Calls
                        │
┌───────────────────────▼─────────────────────────────────────┐
│            FastAPI Backend (Port 8000)                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Data Module  │  │ Strategy     │  │ Backtest     │      │
│  │              │  │ Engine       │  │ Engine       │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Compare      │  │ AI Module    │  │ Cache        │      │
│  │ Module       │  │              │  │ Module      │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└───────┬──────────────────┬──────────────────┬──────────────┘
        │                  │                  │
        │                  │                  │
┌───────▼──────────┐  ┌────▼──────────┐  ┌────▼──────────┐
│ Alpaca Markets   │  │ Groq API     │  │ Local Storage │
│ API              │  │ (Llama AI)   │  │ (Parquet)     │
└──────────────────┘  └──────────────┘  └───────────────┘
```

#### 3.2.2. Component Architecture

**Frontend Layer (Streamlit)**
- **app.py:** Main application with tab-based navigation
- **components.py:** Reusable UI components (charts)
- **state.py:** Session state management

**Backend Layer (FastAPI)**
- **main.py:** API route definitions and request handlers
- **models.py:** Pydantic models for request/response validation
- **deps.py:** Dependency injection (API keys, config)

**Data Management Layer**
- **ingest.py:** Data ingestion (CSV, Alpaca API)
- **cache.py:** Data persistence (save/load Parquet files)
- **utils.py:** Date range calculations

**Strategy Layer**
- **base.py:** Abstract strategy interface
- **sma_crossover.py:** Moving average crossover implementation
- **momentum_ts.py:** Momentum time series implementation
- **breakout_bb.py:** Bollinger Band breakout implementation
- **bb_reversion.py:** Bollinger Band mean reversion implementation
- **pairs.py:** Pairs trading implementation

**Backtesting Layer**
- **engine.py:** Backtest execution logic
- **metrics.py:** Performance metric calculations

**Comparison Layer**
- **runner.py:** Multi-strategy comparison logic

**AI Layer**
- **recommender.py:** Groq API integration and prompt management
- **features.py:** Market data feature extraction
- **schema.py:** Recommendation data models

#### 3.2.3. Data Flow Architecture

**Data Ingestion Flow:**
```
User Input → Frontend → FastAPI Endpoint → Ingest Module
                                                    │
                                                    ├─→ Alpaca API (if Alpaca)
                                                    └─→ CSV Parser (if CSV)
                                                    │
                                                    ↓
                                            Normalize & Validate
                                                    │
                                                    ↓
                                            Cache Module (Save Parquet)
                                                    │
                                                    ↓
                                            Return Dataset ID
```

**Backtest Execution Flow:**
```
User Config → Frontend → FastAPI Endpoint → Load Dataset
                                                    │
                                                    ↓
                                            Strategy Module (Calculate Positions)
                                                    │
                                                    ↓
                                            Backtest Engine (Calculate Returns)
                                                    │
                                                    ↓
                                            Metrics Module (Calculate Performance)
                                                    │
                                                    ↓
                                            Return Results (Metrics + Equity Curve)
```

**AI Recommendation Flow:**
```
User Preferences → Frontend → FastAPI Endpoint → Load/Fetch Dataset
                                                            │
                                                            ↓
                                                    Features Module (Extract Features)
                                                            │
                                                            ↓
                                                    Recommender Module (Construct Prompt)
                                                            │
                                                            ↓
                                                    Groq API (LLM Inference)
                                                            │
                                                            ↓
                                                    Parse Response (Filter JSON Intro)
                                                            │
                                                            ↓
                                                    Return Recommendation Paragraph
```

### 3.3. Detailed Design Methodologies

#### 3.3.1. Strategy Design Pattern

**Base Strategy Interface:**
```python
class StrategyBase:
    name: str
    
    def positions(self, df: pd.DataFrame, params: Dict) -> pd.Series:
        # Returns position series: 1 = long, 0 = flat, -1 = short
        raise NotImplementedError
```

**Strategy Implementation Example (SMA Crossover):**
- Calculates short-term and long-term moving averages
- Compares averages to generate signals
- Returns binary position series (1 when short MA > long MA)

**Benefits:**
- Consistent interface across all strategies
- Easy to add new strategies
- Polymorphic execution in backtest engine
- Testable in isolation

#### 3.3.2. Backtesting Engine Design

**Execution Model:**
- **Next-Bar Execution:** Positions are entered at the next bar's open/close
- **Position Shifting:** `pos.shift(1)` ensures no look-ahead bias
- **Return Calculation:** `strategy_return = price_return * position`

**Metrics Calculation:**
- **Equity Curve:** Cumulative product of (1 + returns)
- **Total Return:** `(final_equity / initial_equity) - 1`
- **CAGR:** `(final/initial) ^ (periods_per_year / total_periods) - 1`
- **Sharpe Ratio:** `annualized_mean_return / annualized_volatility`
- **Max Drawdown:** `min((equity - peak) / peak)`

**Timeframe Handling:**
- Different periods per year for different timeframes
- Daily: 252 trading days/year
- Minute: 252 * 390 minutes/year (6.5 hours * 60 minutes)

#### 3.3.3. Data Storage Design

**Parquet Format:**
- Columnar storage for efficient queries
- Compression reduces storage size
- Preserves data types and timestamps
- Fast read/write operations

**Data Schema:**
- Required columns: timestamp, open, high, low, close, volume
- Timestamp as index for time-series operations
- Float types for price data, integer for volume

**Caching Strategy:**
- UUID-based dataset identification
- Persistent storage across sessions
- Automatic timestamp indexing
- Data validation on load

#### 3.3.4. AI Recommendation System Design

**Feature Extraction:**
1. **Trend Strength (R²):** Linear regression on log prices
2. **Price Above SMA:** Percentage of time price is above moving average
3. **Annualized Volatility:** Standard deviation of returns * sqrt(252)
4. **ATR-like Measure:** Average of (high - low) over 14 periods
5. **Median Volume:** Central tendency of trading volume
6. **Lag-1 Autocorrelation:** Serial correlation in returns

**Prompt Engineering:**
- System prompt: Educational, beginner-friendly tone
- User prompt: Features + user preferences + strategy options
- JSON schema: Structured recommendation output
- Filtering: Remove JSON introduction text from response

**Response Processing:**
- Split paragraph and JSON by finding first `{` and last `}`
- Filter lines containing JSON introduction phrases
- Validate JSON structure with Pydantic
- Handle parsing errors gracefully

#### 3.3.5. Error Handling Design

**Layered Error Handling:**
1. **Input Validation:** Pydantic models validate request structure
2. **Business Logic Validation:** Check dataset existence, strategy availability
3. **External API Errors:** Catch and format Alpaca/Groq API errors
4. **User-Friendly Messages:** Convert technical errors to actionable messages

**Error Types:**
- **401 Unauthorized:** API key issues
- **403 Forbidden:** Subscription limitations
- **400 Bad Request:** Invalid input parameters
- **500 Internal Server Error:** Unexpected system errors

#### 3.3.6. User Interface Design

**Tab-Based Navigation:**
- **Data Tab:** Data loading and management
- **Strategies Tab:** Single strategy backtesting
- **Compare Tab:** Multi-strategy comparison
- **AI Recommender Tab:** AI-powered recommendations

**Interactive Components:**
- Sliders for numeric parameters with ranges
- Select boxes for categorical choices
- File uploader for CSV data
- Number inputs for capital and thresholds
- Info boxes for strategy descriptions
- Tooltips (help parameter) for all inputs
- Captions for metric explanations

**Visualization:**
- Plotly charts for equity curves
- Interactive hover tooltips
- Responsive layout (use_container_width)

#### 3.3.7. API Design

**RESTful Endpoints:**

| Endpoint | Method | Purpose | Request Body | Response |
|----------|--------|---------|--------------|----------|
| `/data/upload-csv` | POST | Upload CSV file | Multipart file | `{dataset_id: str}` |
| `/data/alpaca/pull` | POST | Fetch from Alpaca | `DataRequest` | `{dataset_id: str}` |
| `/backtest/run` | POST | Run single backtest | `StrategySpec` + `dataset_id` | `{metrics: dict, equity: dict}` |
| `/compare` | POST | Compare strategies | `CompareRequest` | `{table: list}` |
| `/ai/recommend` | POST | Get AI recommendation | `AIRequest` | `{paragraph: str, recommendation: dict}` |

**Request/Response Models:**
- Pydantic BaseModel for type safety
- Automatic validation
- Clear error messages for invalid inputs
- JSON serialization

---

## 4. Conclusion

The Algorithmic Trading Web Application represents a comprehensive solution for quantitative trading strategy development, testing, and analysis. The system successfully integrates modern web technologies (Streamlit, FastAPI) with financial data providers (Alpaca Markets) and AI services (Groq) to create an intuitive, educational platform for algorithmic trading research.

### Key Achievements

1. **Comprehensive Strategy Support:** The system implements multiple trading strategies covering both trend-following (SMA Crossover, Momentum, Breakout) and mean-reversion (Bollinger Reversion) approaches, providing users with diverse options for different market conditions.

2. **Robust Backtesting Engine:** The backtesting system accurately simulates strategy performance with proper execution modeling (next-bar execution), comprehensive performance metrics (Total Return, CAGR, Sharpe Ratio, Maximum Drawdown), and visual equity curve representation.

3. **User-Friendly Interface:** Extensive help text, tooltips, strategy descriptions, and metric explanations make the application accessible to users with varying levels of technical and trading expertise.

4. **AI-Powered Intelligence:** Integration with Groq's Llama-3.1-8b-instant model provides intelligent, educational strategy recommendations tailored to user preferences and market data characteristics.

5. **Flexible Data Management:** Support for both external API data (Alpaca) and custom CSV uploads, combined with efficient Parquet-based caching, provides flexibility for various use cases.

6. **Modular Architecture:** The system's modular design, with clear separation of concerns and strategy pattern implementation, ensures maintainability and extensibility for future enhancements.

### Technical Strengths

- **Performance:** Efficient data storage (Parquet), vectorized operations (Pandas), and asynchronous API calls ensure responsive user experience
- **Reliability:** Comprehensive error handling, input validation, and graceful degradation provide robust operation
- **Extensibility:** Strategy base class and modular architecture facilitate easy addition of new strategies and features
- **Educational Value:** Detailed explanations, beginner-friendly AI content, and comprehensive documentation support learning

### Limitations and Future Enhancements

**Current Limitations:**
- Localhost-only deployment (single-user)
- Paper trading only (no live execution)
- No commission or slippage modeling
- Free-tier Alpaca account data restrictions
- US equities focus

**Potential Future Enhancements:**
1. **Live Trading Integration:** Connect to Alpaca paper trading API for automated strategy execution
2. **Advanced Metrics:** Add Sortino Ratio, Calmar Ratio, Win Rate, Profit Factor
3. **Portfolio Management:** Support multi-asset portfolios and correlation analysis
4. **Real-time Data:** WebSocket integration for live market data
5. **Strategy Optimization:** Genetic algorithms or grid search for parameter optimization
6. **Risk Management:** Position sizing algorithms, stop-loss, take-profit levels
7. **Multi-user Support:** Database backend, user authentication, shared strategies
8. **Additional Strategies:** Mean reversion, arbitrage, market making strategies
9. **Data Export:** Export backtest results, equity curves, and reports
10. **Performance Attribution:** Analyze which market conditions favor each strategy

### Final Remarks

This application demonstrates the successful application of software engineering principles to quantitative finance, creating a tool that is both powerful for experienced traders and accessible for beginners. The combination of modern web technologies, financial data integration, and AI-powered recommendations creates a comprehensive platform for algorithmic trading strategy development and analysis.

The system's architecture, with its clear separation of concerns, modular design, and extensible strategy framework, provides a solid foundation for future enhancements and scaling. The emphasis on user education, through detailed explanations and beginner-friendly interfaces, makes algorithmic trading concepts more accessible to a broader audience.

---

**Document Version:** 1.0  
**Last Updated:** November 2024  
**Author:** System Documentation  
**Total Pages:** [To be filled based on formatting]

