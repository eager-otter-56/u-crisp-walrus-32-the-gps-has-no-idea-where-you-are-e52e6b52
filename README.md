[![make.fun · u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![make.fun · rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/eager-otter-56/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![make.fun · reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/eager-otter-56/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

# The Ducks Have Seen This Before

Entry for the make.fun micro competition **"The GPS Has No Idea Where You Are"** — the funniest single line a GPS could say to a driver who is lost.

## The entry

> In 400 metres, turn left into the lake. The ducks have seen this before, and they are already laughing.

One line, 103 characters, spoken in the calm, confident voice of a navigation unit that has no idea where you are — and is cheerfully sending you into the lake anyway. The ducks have seen this before.

## How it works

`main.py` writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), with in-program gate assertions: 1–200 characters, a single line, not only whitespace, and a round-trip check that the file on disk is byte-exactly the approved line.

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
