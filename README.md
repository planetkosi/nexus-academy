# Nexus Academy

A text-based RPG I wrote in Python while learning to code.

You pick a hero name and a class - Knight, Mage, Rogue or Archer - each with its own HP pool and attack list, then fight your way through turn-based battles. Attacks have damage ranges and hit chances (a whirlwind slash can miss, a thrust hits harder but rarely), enemies give XP, and XP ranks your character up.

## Run it

```
python main.py
```

Or play it in the browser: **https://planetkosi.github.io/nexus-academy/** (or open `index.html` through any static server, e.g. `python -m http.server`).

## What's in here

- `main.py` - the whole game: classes, attacks, enemies, battle loop and the opening story
- `index.html` + `worker.js` - the browser version: runs the same `main.py` in a Pyodide worker with an in-page terminal

## Status

Work in progress - the story only goes as far as the first fight for now.
