# Guess The $tonk

Name the stock from its candlestick chart. Three lives, two 50/50s, and more points for fast answers and long streaks.

- **All in:** double points if you're right, two lives gone if you're not. Three per run.
- **Ranks:** climb from Intern to Legend. Each rank has its own colours.
- **Challenge a friend:** the link at the end of a run deals the same charts in the same order, with your score to beat.
- **Surprises:** an elf runs along the candles now and then, and IREN always comes up in the first three charts and Taiwan Semiconductor in the first five. A right answer on a few companies brings visitors.
- **Five ranges:** 1 month to 20 years. The 10 and 20 year charts use a log scale.
- **The story:** after each answer, one line on a day the stock really moved.

`index.html` is the whole game in one file. It runs in any modern browser, including Safari on iOS 14.5 and later.

## Changing it

- `game.html` holds the page, styles and code.
- `data.json` holds the prices and stories: 120 companies, one per line.
- `stories.txt` lists the stories: ticker, date, the reported move where it differs from the closing prices, and the text. Editing it does not change the game until the same text is in `data.json`.
- `art.json` holds the stickers that pop up after a right answer.
- `preview.png` is the picture shown when the link is sent in a message, `icon.png` the home screen icon.
- Run `python3 build.py` to combine them into `index.html`.

## Data

Prices run to December 24, 2026 and are adjusted for splits. They come from [defeatbeta/yahoo-finance-data](https://huggingface.co/datasets/defeatbeta/yahoo-finance-data) (ODC-BY), whose authors intend it for research and educational use.
