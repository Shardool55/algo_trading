from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from typing import Dict

from .models import DataRequest, StrategySpec, CompareRequest, AIRequest
from .data.ingest import ingest_csv, ingest_alpaca
from .data.cache import load_dataset
from .strategies.sma_crossover import SmaCrossover
from .strategies.momentum_ts import MomentumTS
from .strategies.breakout_bb import BreakoutBB
from .strategies.bb_reversion import BBReversion
from .strategies.pairs import PairsBasic
from .backtest.engine import Backtester
from .compare.runner import compare_results
from .ai.recommender import ask_groq

app = FastAPI(title="Algo Backend")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

STRATS = {
    "sma_crossover": SmaCrossover(),
    "momentum_ts": MomentumTS(),
    "breakout_bb": BreakoutBB(),
    "bb_reversion": BBReversion(),
}

@app.post("/data/upload-csv")
async def upload_csv(file: UploadFile = File(...)):
    b = await file.read()
    try:
        dataset_id = await ingest_csv(b)
        return {"dataset_id": dataset_id}
    except Exception as e:
        raise HTTPException(400, str(e))

@app.post("/data/alpaca/pull")
async def alpaca_pull(req: DataRequest):
    if not req.symbol:
        raise HTTPException(400, "symbol required")
    try:
        dataset_id = await ingest_alpaca(req.symbol, req.timeframe, req.horizon)
        return {"dataset_id": dataset_id}
    except Exception as e:
        raise HTTPException(400, str(e))

@app.post("/backtest/run")
async def backtest_run(dataset_id: str, spec: StrategySpec):
    df = load_dataset(dataset_id)
    if spec.name == 'pairs':
        raise HTTPException(400, "Pairs requires combined dataset; use compare/pairs endpoint in Phase 2.")
    strat = STRATS[spec.name]
    pos = strat.positions(df, spec.params)
    bt = Backtester(timeframe=spec.params.get('timeframe','1D'), execution=spec.execution)
    metrics = bt.run_single(df, pos, spec.capital)
    # Thin equity for transport
    eq = metrics.pop('equity_curve')
    return {"metrics": metrics, "equity": eq.reset_index().to_dict(orient='list')}

@app.post("/compare")
async def compare(req: CompareRequest):
    df = load_dataset(req.dataset_id)
    rows = []
    for spec in req.strategies:
        strat = STRATS[spec.name]
        pos = strat.positions(df, spec.params)
        bt = Backtester(timeframe=spec.params.get('timeframe','1D'), execution=spec.execution)
        metrics = bt.run_single(df, pos, spec.capital)
        rows.append({"strategy": spec.name, "metrics": metrics})
    table = compare_results(rows)
    return {
        "table": table.to_dict(orient='records'),
    }

@app.post("/ai/recommend")
async def ai_recommend(req: AIRequest):
    try:
        if req.dataset_id:
            df = load_dataset(req.dataset_id)
        else:
            if not req.symbol:
                raise HTTPException(400, "Either dataset_id or symbol must be provided")
            # lightweight fetch via Alpaca path for the symbol
            from .data.ingest import ingest_alpaca
            dataset_id = await ingest_alpaca(req.symbol, req.timeframe, req.horizon)
            df = load_dataset(dataset_id)
        
        if df.empty:
            raise HTTPException(400, "Dataset is empty")
        
        paragraph, rec = await ask_groq(df, req.capital, req.risk, req.expected_return)
        return {"paragraph": paragraph, "recommendation": rec.model_dump()}
    except ValueError as e:
        raise HTTPException(400, str(e))
    except Exception as e:
        raise HTTPException(500, f"Internal server error: {str(e)}")
