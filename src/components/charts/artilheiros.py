import re
import streamlit as st
import plotly.express as px
import pandas as pd
from src.styles.styles import LAYOUT_DEFAULTS


def _count_goals(event) -> int:
    if pd.isna(event):
        return 0
    return len(re.findall(r"\bG\d+", str(event)))


def render_artilheiros(matches_f: pd.DataFrame, players: pd.DataFrame) -> None:
    col1, col2 = st.columns(2)

    with col1:
        players_f = players.copy()
        players_f["Goals"] = players_f["Event"].apply(_count_goals)

        goleadores = (
            players_f[players_f["Goals"] > 0]
            .groupby("Player Name")["Goals"]
            .sum()
            .reset_index()
            .sort_values("Goals", ascending=False)
            .head(15)
        )
        goleadores.columns = ["Jogador", "Gols"]

        fig = px.bar(
            goleadores.sort_values("Gols"),
            x="Gols", y="Jogador",
            orientation="h",
            color="Gols",
            color_continuous_scale="YlOrRd",
            title="Top 15 Artilheiros Históricos",
            text="Gols",
        )
        fig.update_traces(textposition="outside", marker_line_width=0)
        fig.update_layout(**LAYOUT_DEFAULTS, coloraxis_showscale=False, yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        home_g = matches_f.groupby("Home Team Name")["Home Team Goals"].sum().reset_index()
        home_g.columns = ["País", "Gols"]
        away_g = matches_f.groupby("Away Team Name")["Away Team Goals"].sum().reset_index()
        away_g.columns = ["País", "Gols"]

        total_g = (
            pd.concat([home_g, away_g])
            .groupby("País")["Gols"]
            .sum()
            .reset_index()
            .sort_values("Gols", ascending=False)
            .head(15)
        )

        fig = px.bar(
            total_g.sort_values("Gols"),
            x="Gols", y="País",
            orientation="h",
            color="Gols",
            color_continuous_scale="Teal",
            title="Top 15 Países em Gols Marcados",
            text="Gols",
        )
        fig.update_traces(textposition="outside", marker_line_width=0)
        fig.update_layout(**LAYOUT_DEFAULTS, coloraxis_showscale=False, yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)
