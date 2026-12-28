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
- `public/data/teammates.json`: for each star, their club teammates as positions in `players.json`
- `tools/`: rebuilds the data

## Rebuild the data

    ./tools/fetch.sh
    pip install pandas
    python3 tools/build.py

Figures added by hand for older players are in `tools/extra.py`. The stars used in "club teammates of" questions are listed in `tools/teammates.py`.

## Data

League and European numbers run to the end of 2024/25, and caps to September 2025. Records before the late 1990s have gaps. Sources: Transfermarkt via [football-datasets](https://github.com/salimt/football-datasets), [international_results](https://github.com/martj42/international_results) and Wikipedia records lists.
