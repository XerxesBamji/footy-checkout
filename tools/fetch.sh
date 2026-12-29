#!/usr/bin/env bash
# Downloads the raw tables that build.py reads (about 310 MB) into tools/raw, which git ignores.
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
# player infoboxes from Wikipedia, for players the first source lacks
python3 ../wiki_players.py
# then: build.py (lists who needs a career table), wiki_careers.py, build.py again
