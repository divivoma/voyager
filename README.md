# Supply chain screen

Block diagrams of who supplies whom in four markets: AI and chips, space, automotive and healthcare.
Open `index.html` in a browser to use it. It needs no server or installation.

The data was collected on 23 December 2026 from company filings, releases and press, and may contain mistakes.
Every figure links to its source. Built with Claude, whose maker Anthropic is one of the companies shown.
Not investment advice.

| File | What it holds |
|---|---|
| `data/markets.json` | The tabs, and which company sits in which column |
| `data/companies.json` | Names, tickers, descriptions and key figures |
| `data/links.json` | Who sells what to whom, one link per line |
| `data/unnamed.json` | Large customers a company reports without a name |
| `data/money.json` | Suppliers that invest in, back or buy a customer |
| `data/sources.json` | Short names for the source addresses |
| `template.html` | Page layout, styles and code |
| `build.py` | Checks the data and writes `index.html` |
| `index.html` | The finished page. Never edit it by hand |

## Change something

    python3 build.py --check     # check only
    python3 build.py             # check, then write index.html
    python3 -m http.server 8931 --bind 127.0.0.1   # look at it on http://127.0.0.1:8931
    git add -A && git commit -m "What changed"

After a data review, change `UPDATED` in `build.py`.

## Rules for the data

- `share` is always the percentage of the **seller's** revenue. Leave it `null` if the source gives something else.
- `evidence`: `f` read in the company filing, `s` a company figure quoted by a summary or a release, `p` press,
  `n` no published figure (then `size` stays empty).
- Never estimate a missing figure.
- Public information only.

## License

© 2026 divivoma. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); the full text is in `LICENSE`.

- **Credit:** name divivoma, link to https://github.com/divivoma/supply-chain-screen and to the license, and say if you changed anything.
- **No commercial use:** you may not sell this work or use it mainly for commercial advantage.
- **Same license:** if you share a changed version, use this license too.

The license covers the code, wording, layout and arrangement of the data. The underlying facts, company names and
linked sources belong to their owners or to nobody, and are not covered.
