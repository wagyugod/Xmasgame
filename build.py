# Puts data.json (prices) and art.json (stickers) inside game.html and writes the single-file game, index.html
import pathlib
d=pathlib.Path(__file__).parent
data=(d/'data.json').read_text()
assert '</' not in data
(d/'index.html').write_text((d/'game.html').read_text().replace('@@ART@@',(d/'art.json').read_text()).replace('@@PRICES@@',data))
