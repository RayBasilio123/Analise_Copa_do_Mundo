import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from src.styles.styles import LAYOUT_DEFAULTS


def render_recordes(cups_f: pd.DataFrame, matches_f: pd.DataFrame) -> None:
    col1, col2 = st.columns(2)

    with col1:
        top_jogos = (
            matches_f[["Year", "Home Team Name", "Home Team Goals",
                        "Away Team Goals", "Away Team Name", "Stage"]]
            .copy()
            .assign(Total=lambda d: d["Home Team Goals"] + d["Away Team Goals"])
            .sort_values("Total", ascending=False)
            .head(10)
        )
        top_jogos["Partida"] = (
            top_jogos["Home Team Name"] + " " +
            top_jogos["Home Team Goals"].astype(int).astype(str) + " x " +
            top_jogos["Away Team Goals"].astype(int).astype(str) + " " +
            top_jogos["Away Team Name"] + " (" +
            top_jogos["Year"].astype(str) + ")"
        )

        fig = px.bar(
            top_jogos.sort_values("Total"),
            x="Total", y="Partida",
            orientation="h",
            color="Total",
            color_continuous_scale="Oranges",
            title="Top 10 Partidas com Mais Gols",
            text="Total",
        )
        fig.update_traces(textposition="outside", marker_line_width=0)
        fig.update_layout(**LAYOUT_DEFAULTS, coloraxis_showscale=False, yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = make_subplots(specs=[[{"secondary_y": True}]])
        fig.add_trace(
            go.Bar(
                x=cups_f["Year"], y=cups_f["QualifiedTeams"],
                name="Equipes Qualificadas",
                marker_color="#2d6a4f",
                opacity=0.8,
            ),
            secondary_y=False,
        )
        fig.add_trace(
            go.Scatter(
                x=cups_f["Year"], y=cups_f["MatchesPlayed"],
                name="Partidas Realizadas",
                mode="lines+markers",
                line=dict(color="#f4a261", width=2.5),
                marker=dict(size=8),
            ),
            secondary_y=True,
        )
        fig.update_layout(
            **LAYOUT_DEFAULTS,
            title="Expansão do Torneio ao Longo dos Anos",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            xaxis=dict(tickmode="array", tickvals=cups_f["Year"].tolist()),
        )
        fig.update_yaxes(title_text="Equipes Qualificadas", secondary_y=False)
        fig.update_yaxes(title_text="Partidas Realizadas",  secondary_y=True)
        st.plotly_chart(fig, use_container_width=True)
