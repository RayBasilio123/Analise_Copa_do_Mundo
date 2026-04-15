import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from src.styles.styles import LAYOUT_DEFAULTS


def render_partidas(matches_f: pd.DataFrame) -> None:
    col1, col2 = st.columns(2)

    with col1:
        media_ano = matches_f.groupby("Year").agg(
            Casa=("Home Team Goals", "mean"),
            Fora=("Away Team Goals", "mean"),
        ).reset_index()

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=media_ano["Year"], y=media_ano["Casa"],
            mode="lines+markers", name="Casa",
            line=dict(color="#1a472a", width=2.5),
            marker=dict(size=7),
        ))
        fig.add_trace(go.Scatter(
            x=media_ano["Year"], y=media_ano["Fora"],
            mode="lines+markers", name="Fora",
            line=dict(color="#f4a261", width=2.5, dash="dash"),
            marker=dict(size=7),
        ))
        fig.update_layout(
            **LAYOUT_DEFAULTS,
            title="Média de Gols por Jogo: Casa vs Fora",
            xaxis_title="Ano",
            yaxis_title="Média de Gols",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        gols_fase = (
            matches_f.groupby("Stage")["TotalGoals"]
            .agg(["sum", "mean", "count"])
            .reset_index()
        )
        gols_fase.columns = ["Fase", "Total", "Média", "Partidas"]
        gols_fase = gols_fase.sort_values("Média", ascending=False).head(12)

        fig = px.bar(
            gols_fase,
            x="Fase", y="Média",
            color="Média",
            color_continuous_scale="Reds",
            title="Média de Gols por Fase",
            text=gols_fase["Média"].apply(lambda v: f"{v:.2f}"),
        )
        fig.update_traces(textposition="outside", marker_line_width=0)
        fig.update_layout(
            **LAYOUT_DEFAULTS,
            coloraxis_showscale=False,
            xaxis_tickangle=-35,
            xaxis_title="",
        )
        st.plotly_chart(fig, use_container_width=True)
