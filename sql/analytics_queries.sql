USE crickbuzz;

-- Q1: Total number of matches?
SELECT COUNT(*) AS total_matches
FROM matches;

-- Q2: List all unique teams (team1 + team2 combined)?
SELECT DISTINCT team
FROM (
    SELECT team1 AS team FROM matches
    UNION
    SELECT team2 AS team FROM matches
) AS all_teams;

-- Q3: Count matches played in each city
SELECT city, COUNT(*) AS total_matches
FROM matches
GROUP BY city
ORDER BY total_matches DESC;

-- Q4: Count matches played in each venue
SELECT venue, COUNT(*) AS total_matches
FROM matches
GROUP BY venue
ORDER BY total_matches DESC;

-- Q5: How many matches are completed (have a winner)?
SELECT COUNT(*) AS completed_matches
FROM matches
WHERE winner IS NOT NULL;

-- Q6: How many matches are ongoing (no winner)?
SELECT COUNT(*) AS ongoing_matches
FROM matches
WHERE winner IS NULL;

-- Q7: List all matches where team1_score > 200
SELECT match_id, team1, team2, team1_score, team2_score
FROM matches
WHERE team1_score > 200;

-- Q8: List matches played after a specific date
SELECT match_id, team1, team2, match_date
FROM matches
WHERE match_date > '2026-01-01';

-- Q9: Which team has won the most matches?
SELECT winner, COUNT(*) AS total_wins
FROM matches
WHERE winner IS NOT NULL
GROUP BY winner
ORDER BY total_wins DESC
limit 1;

-- Q10: Count wins per team
SELECT winner AS team, COUNT(*) AS total_wins
FROM matches
WHERE winner IS NOT NULL
GROUP BY winner
ORDER BY total_wins DESC;

-- Q11: Which city has hosted the most matches?
SELECT city, COUNT(*) AS total_matches
FROM matches
GROUP BY city
ORDER BY total_matches DESC
LIMIT 1;

-- Q12: Average score of team1
SELECT AVG(team1_score) AS avg_team1_score
FROM matches;

-- Q13: Average score of team2
SELECT AVG(team2_score) AS avg_team2_score
FROM matches;

-- Q14: Highest team1_score ever
SELECT MAX(team1_score) AS highest_team1_score
FROM matches;

-- Q15: Highest team2_score ever
SELECT MAX(team2_score) AS highest_team2_score
FROM matches;

-- Q16: Match with highest total score (team1 + team2)
SELECT match_id, team1, team2,
       (team1_score + team2_score) AS total_score
FROM matches
WHERE team1_score IS NOT NULL AND team2_score IS NOT NULL
ORDER BY total_score DESC
LIMIT 1;

-- Q17: Top 5 highest scoring matches (by total runs)
SELECT match_id, team1, team2,
       (team1_score + team2_score) AS total_score
FROM matches
WHERE team1_score IS NOT NULL
  AND team2_score IS NOT NULL
ORDER BY total_score DESC
LIMIT 5;

-- Q18: Which venue has the highest average total score?
SELECT venue,
       AVG(team1_score + team2_score) AS avg_total_score
FROM matches
WHERE team1_score IS NOT NULL
  AND team2_score IS NOT NULL
GROUP BY venue
ORDER BY avg_total_score DESC
LIMIT 1;

-- Q19: Win percentage of each team
SELECT team,
       SUM(wins) AS total_wins,
       COUNT(*) AS total_matches,
       ROUND((SUM(wins) / COUNT(*)) * 100, 2) AS win_percentage
FROM (
    SELECT team1 AS team,
           CASE WHEN winner = team1 THEN 1 ELSE 0 END AS wins
    FROM matches
    UNION ALL
    SELECT team2 AS team,
           CASE WHEN winner = team2 THEN 1 ELSE 0 END AS wins
    FROM matches
) AS all_matches
GROUP BY team
ORDER BY win_percentage DESC;

-- Q20: Which team wins more when playing as team1 vs team2?
SELECT team,
       SUM(team1_wins) AS wins_as_team1,
       SUM(team2_wins) AS wins_as_team2
FROM (
    SELECT team1 AS team,
           CASE WHEN winner = team1 THEN 1 ELSE 0 END AS team1_wins,
           0 AS team2_wins
    FROM matches
    UNION ALL
    SELECT team2 AS team,
           0 AS team1_wins,
           CASE WHEN winner = team2 THEN 1 ELSE 0 END AS team2_wins
    FROM matches
) AS team_position_wins
GROUP BY team
ORDER BY (wins_as_team1 + wins_as_team2) DESC;

-- Q21: Compare average score of winning team vs losing team
SELECT
    ROUND(AVG(
        CASE
            WHEN winner = team1 THEN team1_score
            WHEN winner = team2 THEN team2_score
        END
    ), 2) AS avg_winning_score,
    ROUND(AVG(
        CASE
            WHEN winner = team1 THEN team2_score
            WHEN winner = team2 THEN team1_score
        END
    ), 2) AS avg_losing_score
FROM matches
WHERE winner IS NOT NULL
  AND team1_score IS NOT NULL
  AND team2_score IS NOT NULL;

-- Q22: Find matches where team1 scored more but still lost
SELECT match_id, team1, team2, team1_score, team2_score, winner
FROM matches
WHERE team1_score > team2_score
  AND winner = team2;

-- Q23: Find close matches (score difference < 10)
SELECT match_id, team1, team2, team1_score, team2_score,
       ABS(team1_score - team2_score) AS score_difference,
       winner
FROM matches
WHERE team1_score IS NOT NULL
  AND team2_score IS NOT NULL
  AND ABS(team1_score - team2_score) < 10
ORDER BY score_difference ASC;

-- Q24: Best team combinations / rivalries by repeated matchups
SELECT
    team_a,
    team_b,
    COUNT(*) AS total_matches,
    AVG(team1_score + team2_score) AS avg_total_score,
    MAX(team1_score + team2_score) AS highest_total_score
FROM (
    SELECT
        CASE WHEN team1 < team2 THEN team1 ELSE team2 END AS team_a,
        CASE WHEN team1 < team2 THEN team2 ELSE team1 END AS team_b,
        team1_score,
        team2_score
    FROM matches
    WHERE team1_score IS NOT NULL
      AND team2_score IS NOT NULL
) AS pairs
GROUP BY team_a, team_b
HAVING COUNT(*) >= 2
ORDER BY avg_total_score DESC;

-- Q25: Time-series analysis of team scoring performance
SELECT
    team,
    YEAR(match_date) AS match_year,
    QUARTER(match_date) AS match_quarter,
    COUNT(*) AS matches_played,
    ROUND(AVG(score), 2) AS avg_score,
    CASE
        WHEN AVG(score) > LAG(AVG(score)) OVER (
            PARTITION BY team
            ORDER BY YEAR(match_date), QUARTER(match_date)
        ) THEN 'Improving'
        WHEN AVG(score) < LAG(AVG(score)) OVER (
            PARTITION BY team
            ORDER BY YEAR(match_date), QUARTER(match_date)
        ) THEN 'Declining'
        ELSE 'Stable'
    END AS performance_trend
FROM (
    SELECT team1 AS team, team1_score AS score, match_date
    FROM matches
    WHERE team1_score IS NOT NULL
    UNION ALL
    SELECT team2 AS team, team2_score AS score, match_date
    FROM matches
    WHERE team2_score IS NOT NULL
) AS team_scores
GROUP BY team, YEAR(match_date), QUARTER(match_date)
HAVING COUNT(*) >= 1
ORDER BY team, match_year, match_quarter;
