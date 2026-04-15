import pandas as pd
import streamlit as st

DATA_DIR = "data"


@st.cache_data
def load_data() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    cups    = pd.read_csv(f"{DATA_DIR}/WorldCups.csv")
    matches = pd.read_csv(f"{DATA_DIR}/WorldCupMatches.csv")
    players = pd.read_csv(f"{DATA_DIR}/WorldCupPlayers.csv")

    cups = _clean_cups(cups)
    matches = _clean_matches(matches)

    return cups, matches, players


def _clean_cups(df: pd.DataFrame) -> pd.DataFrame:
    df["Attendance"] = (
        df["Attendance"]
        .astype(str)
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False)
    )
    df["Attendance"] = pd.to_numeric(df["Attendance"], errors="coerce")
    df["Year"] = df["Year"].astype(int)
    return df


def _clean_matches(df: pd.DataFrame) -> pd.DataFrame:
    for col in ["Home Team Goals", "Away Team Goals", "Attendance",
                "Half-time Home Goals", "Half-time Away Goals"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["TotalGoals"] = df["Home Team Goals"] + df["Away Team Goals"]
    df = df.dropna(subset=["Year", "Home Team Name", "Away Team Name"])
    df["Year"] = df["Year"].astype(int)
    return df


def apply_filters(
    cups: pd.DataFrame,
    matches: pd.DataFrame,
    ano_range: tuple[int, int],
    paises: list[str],
) -> tuple[pd.DataFrame, pd.DataFrame]:
    cups_f = cups[
        (cups["Year"] >= ano_range[0]) & (cups["Year"] <= ano_range[1])
    ].copy()

    matches_f = matches[
        (matches["Year"] >= ano_range[0]) & (matches["Year"] <= ano_range[1])
    ].copy()

    if paises:
        matches_f = matches_f[
            matches_f["Home Team Name"].isin(paises) |
            matches_f["Away Team Name"].isin(paises)
        ]

    return cups_f, matches_f
