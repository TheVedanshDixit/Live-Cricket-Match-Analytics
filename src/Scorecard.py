import requests
import pandas as pd
from config import get_rapidapi_headers

# ==============================
# API CONFIG
# ==============================
headers = get_rapidapi_headers()

# ==============================
# GET RAW SCORECARD
# ==============================
def get_scorecard(match_id):
    url = f"https://cricbuzz-cricket.p.rapidapi.com/mcenter/v1/{match_id}/scard"
    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()
    data = response.json()
    return data

# ==============================
# EXTRACT SCORECARD DATA
# ==============================
def extract_scorecard(data):
    scorecard = data.get("scorecard", [])

    if not scorecard:
        print("No scorecard available")
        return None, None

    innings_summary = []
    player_rows = []

    # unique batting teams nikaal lo
    all_teams = []
    for inn in scorecard:
        t = inn.get("batteamname")
        if t and t not in all_teams:
            all_teams.append(t)

    for innings in scorecard:
        team = innings.get("batteamname")
        score = innings.get("score")
        wickets = innings.get("wickets")
        overs = innings.get("overs")

        # opposite team nikaalna
        bowling_team = None
        for t in all_teams:
            if t != team:
                bowling_team = t
                break

        if bowling_team is None:
            bowling_team = "Opposition"

        innings_summary.append({
            "team": team,
            "score": score,
            "wickets": wickets,
            "overs": overs
        })

        # ------------------------------
        # BATTING
        # ------------------------------
        batsmen = innings.get("batsman", [])
        for b in batsmen:
            player_rows.append({
                "team": team,
                "section": "batting",
                "name": b.get("name"),
                "runs": b.get("runs"),
                "balls": b.get("balls"),
                "fours": b.get("fours"),
                "sixes": b.get("sixes"),
                "strike_rate": b.get("strkrate"),
                "dismissal": b.get("outdec")
            })

        # ------------------------------
        # BOWLING
        # ------------------------------
        bowlers = innings.get("bowler", [])
        for bw in bowlers:
            player_rows.append({
                "team": bowling_team,
                "section": "bowling",
                "name": bw.get("name"),
                "overs": bw.get("overs"),
                "maidens": bw.get("maidens"),
                "wickets": bw.get("wickets"),
                "runs_given": bw.get("runs"),
                "economy": bw.get("economy")
            })

    summary_df = pd.DataFrame(innings_summary)
    players_df = pd.DataFrame(player_rows)

    return summary_df, players_df

# ==============================
# DISPLAY CLEAN OUTPUT
# ==============================
def print_scorecard(summary_df, players_df):
    if summary_df is None or players_df is None:
        return

    print("\n================ SCORE SUMMARY ================\n")
    print(summary_df)

    teams = players_df["team"].dropna().unique()

    for team in teams:
        print(f"\n================ {team} ================\n")

        batting_df = players_df[
            (players_df["team"] == team) &
            (players_df["section"] == "batting")
        ][["name", "runs", "balls", "fours", "sixes", "strike_rate", "dismissal"]]

        bowling_df = players_df[
            (players_df["team"] == team) &
            (players_df["section"] == "bowling")
        ][["name", "overs", "maidens", "wickets", "runs_given", "economy"]]

        print("----- BATTING -----")
        if not batting_df.empty:
            print(batting_df.to_string(index=False))
        else:
            print("No batting data")

        print("\n----- BOWLING -----")
        if not bowling_df.empty:
            print(bowling_df.to_string(index=False))
        else:
            print("No bowling data")

# ==============================
# MAIN
# ==============================
if __name__ == "__main__":
    match_id = 151878

    data = get_scorecard(match_id)
    summary_df, players_df = extract_scorecard(data)
    print_scorecard(summary_df, players_df)
