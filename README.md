# Footy Checkout

A football quiz played like darts. Each game deals a random question, such as "AC Milan, Serie A appearances". Name footballers, and their numbers come off your score until someone checks out.

## Run it

It is a static page with no build step:

    npx serve public

It needs a web server, because the page fetches its data files.

## Layout

- `public/index.html`: the whole game (HTML, CSS and JavaScript)
- `public/data/players.json`: one row per player: name, nationality, birth year, then repeating groups of competition, club index, appearances, goals, assists (-1 means unknown)
- `public/data/clubs.json`: club names, looked up by index
- `public/data/groups.json`: groups of players used to narrow a question (teammates, managers, title winners, positions and so on), as gaps between positions in `players.json`
- `public/data/stats.json`: extra numbers (cards, clean sheets, penalties, single seasons, transfer fees), as pairs of gap to the next position and number
- `tools/`: rebuilds the data
- `tools/awards.json`: award winners and Euro squads read from Wikipedia by `tools/wiki.py`

## Rebuild the data

    ./tools/fetch.sh
    pip install pandas
    python3 tools/build.py

Figures added by hand for older players are in `tools/extra.py`. Odd one-off questions (ages, decades, London clubs, surnames, star signs, money) are in `tools/ideas.py`, which is the place to add more. The stars, managers and winners used in questions are listed in `tools/groups.py`.

## Data

League and European numbers run to the end of 2024/25, and caps to September 2025. Records before the late 1990s have gaps. Sources: Transfermarkt via [football-datasets](https://github.com/salimt/football-datasets), [international_results](https://github.com/martj42/international_results), the [Fjelstul World Cup Database](https://github.com/jfjelstul/worldcup) (© Joshua C. Fjelstul, CC BY-SA 4.0, matched and cut down here) and Wikipedia (records and award lists, squads, and league totals for about 900 players the first source lacks; text under CC BY-SA 4.0).
