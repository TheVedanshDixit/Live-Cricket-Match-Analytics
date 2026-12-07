# Live Cricket Match Analytics

A Python + Streamlit application that retrieves current cricket match information from the Cricbuzz API through RapidAPI, stores match summaries in MySQL, and displays match and scorecard analytics.

## Implemented features

- Fetches the current live-match list from the Cricbuzz RapidAPI endpoint.
- Extracts match ID, teams, match status, date, venue, city, winner, and available innings scores.
- Inserts match records into MySQL and updates existing records by match_id.
- Displays total, live/ongoing, and completed match counts in Streamlit.
- Shows a match table and lets users select a match for its scorecard.
- Displays innings summaries, batting and bowling tables, and player performance bar charts.
- Includes 25 MySQL analytics queries covering match counts, teams, cities, venues, wins, scores, and performance trends.

> Scope note: The included application currently implements the live-match and scorecard dashboard described above. Additional ideas such as full player CRUD screens or separate top-player-stat pages are not represented as completed features in this source package.

## Technology stack

- Python
- Streamlit
- MySQL
- RapidAPI (Cricbuzz API)
- REST API requests and JSON responses
- Pandas

## Project structure

\`\`\`text
Live-Cricket-Match-Analytics/
├── data/
│   └── sample_live_matches.json
├── sql/
│   ├── analytics_queries.sql
│   └── schema.sql
├── src/
│   ├── app.py
│   ├── main.py
│   ├── Scorecard.py
│   └── config.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
\`\`\`

## Setup

### 1. Create and activate a virtual environment

\`\`\`bash
python -m venv .venv
\`\`\`

Windows PowerShell:

\`\`\`powershell
.venv\Scripts\Activate.ps1
\`\`\`

macOS/Linux:

\`\`\`bash
source .venv/bin/activate
\`\`\`

### 2. Install dependencies

\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 3. Configure credentials

Copy .env.example to .env and set your own RapidAPI key and MySQL password:

\`\`\`text
RAPIDAPI_KEY=your_own_key
MYSQL_PASSWORD=your_local_mysql_password
\`\`\`

Do not commit .env. The repository ignores it through .gitignore.

### 4. Create the MySQL database and table

Run the schema script in MySQL:

\`\`\`bash
mysql -u root -p < sql/schema.sql
\`\`\`

Update MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, and MYSQL_DATABASE in .env if your local configuration differs.

### 5. Run the dashboard

From the repository root:

\`\`\`bash
streamlit run src/app.py
\`\`\`

The app fetches the live-match list when the application module is loaded. Selecting a match requests its scorecard from the Cricbuzz API.

## SQL analytics

sql/analytics_queries.sql contains 25 example queries for the matches table. Run them after the database has received match records. The sample query set includes match counts, team and venue summaries, completed/ongoing matches, winning teams, score aggregates, close-match analysis, and quarterly scoring trends.

## Configuration and security

- RapidAPI credentials are read from RAPIDAPI_KEY and RAPIDAPI_HOST environment variables.
- MySQL connection settings are read from MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, and MYSQL_DATABASE.
- No real API key or database password is included in the repository.
- If a key or password was previously stored in source code or shared in an archive, rotate it before publishing and use a new value in your local .env file.

## Sample data

data/sample_live_matches.json is a saved example response for reference. The application requests fresh match data from the API when run; the sample JSON is not treated as a live feed.
