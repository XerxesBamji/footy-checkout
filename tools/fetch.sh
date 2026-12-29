#!/usr/bin/env bash
# Downloads the raw tables that build.py reads (about 560 MB) into tools/raw, which git ignores.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p raw; cd raw
T=main/datalake/transfermarkt
for f in player_performances player_profiles player_national_performances transfer_history player_market_value; do
  curl -fL "https://raw.githubusercontent.com/salimt/football-datasets/$T/$f/$f.csv" -o "$f.csv"
  if head -c 60 "$f.csv" | grep -q git-lfs; then
    curl -fL "https://media.githubusercontent.com/media/salimt/football-datasets/$T/$f/$f.csv" -o "$f.csv"
  fi
done
R=https://raw.githubusercontent.com/martj42/international_results/master
curl -fL $R/results.csv -o res.csv; curl -fL $R/goalscorers.csv -o gs.csv
W=https://raw.githubusercontent.com/jfjelstul/worldcup/master/data-csv
curl -fL $W/squads.csv -o wc_squads.csv; curl -fL $W/player_appearances.csv -o wc_apps.csv; curl -fL $W/players.csv -o wc_players.csv
# every match in the big leagues and cups since 2012 (its own updates stopped in July 2026)
U=https://pub-e682421888d945d684bcae8890b0ec20.r2.dev/data
for f in appearances players games clubs transfers player_valuations game_lineups game_events national_teams; do curl -fL $U/$f.csv.gz -o tm_$f.csv.gz; done
# the Premier League's own records, by season and club. Run this and build.py again to bring this season up to date
python3 ../official.py
