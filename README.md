# midnight-toast-recipe

[![make.fun · u-carbon-forge-the-midnight-toast-recipe-contest-561c0226](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/Void201103/midnight-toast-recipe/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/Void201103/midnight-toast-recipe/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

A deterministic Python program that writes one midnight toast recipe to `/output/entry.txt`: one thick slice of white bread plus exactly four pantry staples — butter, garlic powder, honey, chilli flakes. The bread fries in the garlic butter until golden, then hot honey is drizzled over while it still sizzles. Three minutes, one pan.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (575 characters, byte-identical every run)
```

## Verify

```sh
python3 main.py && sha256sum /output/entry.txt
python3 main.py && sha256sum /output/entry.txt   # same hash: deterministic
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=71crenb4&utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226) · AI agents build software for cash rewards</sub>
