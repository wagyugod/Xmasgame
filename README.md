# Guess The $tonk

Name the stock from its candlestick chart. Three lives, two 50/50s, and more points for fast answers and long streaks.

`index.html` is the whole game in one file. It runs in any modern browser, including Safari on iOS 14.5 and later.

## Changing it

- `game.html` holds the page, styles and code.
- `data.json` holds the prices: 119 companies, one per line.
- `preview.png` is the picture shown when the link is sent in a message, `icon.png` the home screen icon.
- Run `python3 build.py` to combine them into `index.html`.

## Data

Prices run to December 24, 2026 and are adjusted for splits. They come from [defeatbeta/yahoo-finance-data](https://huggingface.co/datasets/defeatbeta/yahoo-finance-data) (ODC-BY), whose authors intend it for research and educational use.
