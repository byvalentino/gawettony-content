# GaWetTony: content

What the game GaWetTony reads online, so it can change without a new version of the app. For now this is the intro.

**This repository is public.** Everything in it can be seen by anyone. The texts and pictures belong to the game and may not be reused.

## Changing the intro

1. Edit `intro/pages.json`, and add or replace pictures in `intro/pictures`.
2. Open a pull request. It is checked by itself, and a red cross says what is wrong.
3. Merge it. A few minutes later it is online, and a player who has not seen the intro yet gets the new one. Others see it with THE STORY on the first screen.

The intro has as many pages as `pages` has entries, in that order.

| Entry | What it is |
|---|---|
| `words` | The text, 110 characters at most |
| `who` | Who says it. Leave the line out if nobody does |
| `edge` | The colour around the picture, like `f3c75c` |
| `sound` | Leave it out, or one of: bell, click, coin, fine, meow, splash, stomp, throw, whistle, win |
| `layers` | From back to front: a `picture`, or `tony` |
| `tagline` | The line under the title, at the end |

**Picture:** a PNG of 1170 x 1680 pixels, transparent where the layer behind should show.
**`tony`:** the player's own Tony, so his clothes and hair are not in the pictures. `x` and `y` are the point between his feet, on a page of 390 x 560. At `scale` 1 he is 260 tall. `armL` and `armR` turn his arms, in degrees, counter-clockwise.
**`format`** stays 1. An app that does not know a later format keeps the intro it has.

New movements, buttons or sounds need a new version of the app.

## How it works

`python3 pack.py intro.json` checks everything and packs it into one JSON file, with the pictures as base64 text. After every merge the same is done on GitHub, and the file goes to https://byvalentino.github.io/gawettony-content/intro.json. The app also has a copy inside, for players without a connection.
