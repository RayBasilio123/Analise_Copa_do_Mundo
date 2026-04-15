import streamlit as st
import plotly.express as px
import pandas as pd
from src.styles.styles import LAYOUT_DEFAULTS


def render_historico(cups_f: pd.DataFrame) -> None:
    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            cups_f,
            x="Year", y="GoalsScored",
            color="GoalsScored",
            color_continuous_scale="Greens",
            title="Gols Marcados por Edição",
            labels={"GoalsScored": "Gols", "Year": "Ano"},
            text="GoalsScored",
        )
        fig.update_traces(textposition="outside", marker_line_width=0)
        fig.update_layout(
            **LAYOUT_DEFAULTS,
            coloraxis_showscale=False,
            xaxis=dict(tickmode="array", tickvals=cups_f["Year"].tolist()),
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.area(
            cups_f,
            x="Year", y="Attendance",
            title="Público Total por Edição",
            labels={"Attendance": "Público", "Year": "Ano"},
            color_discrete_sequence=["#2d6a4f"],
        )
        fig.update_traces(fill="tozeroy", line_color="#1a472a")
        fig.update_layout(**LAYOUT_DEFAULTS, yaxis_tickformat=",")
        st.plotly_chart(fig, use_container_width=True)
