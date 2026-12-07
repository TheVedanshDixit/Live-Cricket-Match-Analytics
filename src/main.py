import pandas as pd
import requests
from datetime import datetime
from config import get_rapidapi_headers, get_mysql_config

url = "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/live"
headers = get_rapidapi_headers()

response = requests.get(url, headers=headers, timeout=30)
response.raise_for_status()
data = response.json()

print("API SUCCESS")

#Extracting data from live match jason#

matches_list = []

for match_type in data['typeMatches']:
    for series in match_type['seriesMatches']:
        if 'seriesAdWrapper' in series:
            for match in series['seriesAdWrapper']['matches']:
                info = match['matchInfo']
                match_id = info['matchId']
                team1 = info['team1']['teamName']
                team2 = info['team2']['teamName']
                status = info['status']
                match_date = datetime.fromtimestamp(int(info['startDate']) / 1000)
                venue = info['venueInfo']['ground']
                city = info['venueInfo']['city']
                #winnerlogic

                winner = None
                if "won" in status:
                    winner = status.split(" won")[0]

                #scores
                team1_score = None
                team2_score = None
                score = match.get('matchScore')

                if score:
                    if 'team1Score' in score:
                        team1_score = score['team1Score'].get('inngs1', {}).get('runs')
                    if 'team2Score' in score:
                        team2_score = score['team2Score'].get('inngs1', {}).get('runs')

                matches_list.append([ match_id, team1, team2, status,
                                      match_date, venue, city, winner,
                                      team1_score, team2_score

                ])

df = pd.DataFrame(matches_list, columns=[
'match_id','team1','team2','status',
'match_date','venue','city',
'winner','team1_score','team2_score'
])

print(df.head())

df = df.astype(object)

df = df.where(pd.notnull(df), None)

print(len(df))

#sql connection

import mysql.connector

conn = mysql.connector.connect(**get_mysql_config())

cursor = conn.cursor()

query = """
INSERT INTO matches
( match_id, team1, team2, status,
match_date, venue, city, winner,
team1_score, team2_score )
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)

ON DUPLICATE KEY UPDATE
team1 = VALUES(team1),
team2 = VALUES(team2),
status = VALUES(status),
match_date = VALUES(match_date),
venue = VALUES(venue),
city = VALUES(city),
winner = VALUES(winner),
team1_score = VALUES(team1_score),
team2_score = VALUES(team2_score)
"""

for index, row in df.iterrows():
    cursor.execute(query,(
        row['match_id'],
        row['team1'],
        row['team2'],
        row['status'],
        row['match_date'],
        row['venue'],
        row['city'],
        row['winner'],
        row['team1_score'],
        row['team2_score']
    ))
conn.commit()

print("DATA INSERTED")
