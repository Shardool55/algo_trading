import plotly.graph_objects as go
import pandas as pd

def equity_chart(equity_df: pd.DataFrame, title: str = "Equity Curve"):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=equity_df['timestamp'], y=equity_df['equity'], mode='lines', name='Equity'))
    fig.update_layout(title=title, xaxis_title='Time', yaxis_title='Equity', height=350)
    return fig
