import streamlit as st
import pandas as pd
from main import df as live_df
from Scorecard import get_scorecard, extract_scorecard

st.set_page_config(page_title="Cricket Dashboard", layout="wide")

# ==============================
# CUSTOM CSS
# ==============================
st.markdown("""
<style>

/* FULL BACKGROUND */
.stApp {
    background: linear-gradient(135deg, #0f172a, #020617);
}

/* TITLE */
.dashboard-title {
    font-size: 42px;
    font-weight: 900;
    color: #ffffff;
}

/* SUBTITLE */
section div p {
    color: #cbd5f5 !important;
    font-size: 16px;
}

/* SECTION HEADINGS */
.section-title {
    font-size: 26px;
    font-weight: 700;
    color: #f1f5f9;
}

/* CARDS */
.small-card {
    background: linear-gradient(135deg, #3b82f6, #1d4ed8);
    color: white;
    padding: 20px;
    border-radius: 16px;
    text-align: center;
    box-shadow: 0 8px 25px rgba(59,130,246,0.4);
}

/* TABLE FIX */
[data-testid="stDataFrame"] {
    background-color: #0f172a;
    color: white;
}

/* SELECT BOX */
div[data-baseweb="select"] {
    background-color: #1e293b !important;
    color: white !important;
}

/* LABEL TEXT */
label {
    color: #e2e8f0 !important;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)

# ==============================
# HEADER
# ==============================
st.markdown('<div class="dashboard-title">.Cricket Live Dashboard</div>', unsafe_allow_html=True)
st.caption("Live matches + scorecard view")

# ==============================
# TOP SUMMARY CARDS
# ==============================
total_matches = len(live_df)
completed_matches = live_df['status'].astype(str).str.contains("won", case=False, na=False).sum()
live_matches_count = total_matches - completed_matches

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(f"""
    <div class="small-card">
        <h3>Total Matches</h3>
        <p>{total_matches}</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="small-card">
        <h3>Live / Ongoing</h3>
        <p>{live_matches_count}</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="small-card">
        <h3>Completed</h3>
        <p>{completed_matches}</p>
    </div>
    """, unsafe_allow_html=True)

# ==============================
# LIVE MATCHES SECTION
# ==============================
st.markdown('<div class="section-title">📋 Live Matches Table</div>', unsafe_allow_html=True)

live_table = live_df[['match_id', 'team1', 'team2', 'status', 'team1_score', 'team2_score']].copy()
st.dataframe(live_table, use_container_width=True)

# ==============================
# MATCH SELECTION
# ==============================
st.markdown('<div class="section-title">🎯 Select Match for Scorecard</div>', unsafe_allow_html=True)

match_options = {
    f"{row['team1']} vs {row['team2']} ({row['match_id']})": row['match_id']
    for _, row in live_df.iterrows()
}

selected_label = st.selectbox("Choose a match", list(match_options.keys()))
selected_match = match_options[selected_label]

# ==============================
# SCORECARD SECTION
# ==============================
data = get_scorecard(selected_match)
summary_df, players_df = extract_scorecard(data)

if summary_df is not None and players_df is not None:

    st.markdown('<div class="section-title">📊 Score Summary</div>', unsafe_allow_html=True)

    cols = st.columns(len(summary_df))
    for i, (_, row) in enumerate(summary_df.iterrows()):
        with cols[i]:
            st.markdown(f"""
            <div class="card">
                <h3 style="margin:0;color:#0f172a;">{row['team']}</h3>
                <p style="font-size:28px;font-weight:800;color:#2563eb;margin:10px 0 5px 0;">
                    {row['score']}/{row['wickets']}
                </p>
                <p style="margin:0;color:#475569;">Overs: {row['overs']}</p>
            </div>
            """, unsafe_allow_html=True)

    # ==============================
    # BATTING + CHART
    # ==============================
    st.markdown('<div class="section-title">🏏 Batting Performance</div>', unsafe_allow_html=True)

    batting_df = players_df[players_df["section"] == "batting"].copy()
    batting_chart = batting_df[["name", "runs"]].dropna()
    batting_chart = batting_chart.set_index("name")

    left1, right1 = st.columns([1.2, 1])

    with left1:
        st.dataframe(
            batting_df[["team", "name", "runs", "balls", "fours", "sixes", "strike_rate", "dismissal"]],
            use_container_width=True
        )

    with right1:
        st.bar_chart(batting_chart)

    # ==============================
    # BOWLING + CHART
    # ==============================
    st.markdown('<div class="section-title">🎯 Bowling Performance</div>', unsafe_allow_html=True)

    bowling_df = players_df[players_df["section"] == "bowling"].copy()
    bowling_chart = bowling_df[["name", "wickets"]].dropna()
    bowling_chart = bowling_chart.set_index("name")

    left2, right2 = st.columns([1.2, 1])

    with left2:
        st.dataframe(
            bowling_df[["team", "name", "overs", "maidens", "wickets", "runs_given", "economy"]],
            use_container_width=True
        )

    with right2:
        st.bar_chart(bowling_chart)

else:
    st.warning("No scorecard available for this match.")
