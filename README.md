# python-programming-game

A browser game for learning Python basics: data types, loops, functions and user input.

## Play

Open `quiz_game/index.html` in a browser. If the code runner doesn't load, serve the folder:

```
python -m http.server
```

then open http://localhost:8000/quiz_game/

- **Quiz levels**: Warm-up, Loops, Functions, User input and a Boss level. Read code, predict the output. Lives, combos, speed bonus, 50:50 and Skip power-ups, stars, XP ranks and badges.
- **Code challenges**: 8 tasks checked by real Python running in the browser ([Pyodide](https://pyodide.org)).
- **Playground**: run any Python code, with an Input box for `input()`.

The code runner needs an internet connection the first time to download Python.

## Terminal version

```
python src/ai5/quiz.py
```

Or, with [uv](https://docs.astral.sh/uv/), run the installed `ai5` command:

```
uv run ai5
```

A small quiz game written with functions, loops and `input()`.

## Notes

`basics_python.ipynb` has the basics the game builds on: strings, int, float, bool, list, tuple, dict and set.
