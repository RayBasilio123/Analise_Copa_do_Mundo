import streamlit as st
import plotly.express as px
import pandas as pd
from src.styles.styles import LAYOUT_DEFAULTS


def render_paises(cups_f: pd.DataFrame) -> None:
    col1, col2 = st.columns(2)

    with col1:
        titulos = cups_f["Winner"].value_counts().reset_index()
        titulos.columns = ["País", "Títulos"]

        fig = px.bar(
            titulos.sort_values("Títulos"),
            x="Títulos", y="País",
            orientation="h",
            color="Títulos",
            color_continuous_scale="Greens",
            title="Títulos por País",
            text="Títulos",
        )
        fig.update_traces(textposition="outside", marker_line_width=0)
        fig.update_layout(**LAYOUT_DEFAULTS, coloraxis_showscale=False, yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        finais = (
            pd.concat([cups_f["Winner"], cups_f["Runners-Up"]])
            .value_counts()
            .reset_index()
        )
        finais.columns = ["País", "Finais"]

        fig = px.bar(
            finais.head(12).sort_values("Finais"),
            x="Finais", y="País",
            orientation="h",
            color="Finais",
            color_continuous_scale="Blues",
            title="Aparições em Finais (Campeão + Vice)",
            text="Finais",
        )
        fig.update_traces(textposition="outside", marker_line_width=0)
        fig.update_layout(**LAYOUT_DEFAULTS, coloraxis_showscale=False, yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)
