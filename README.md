# Algo TicTacToe (`TiC`)

A lightweight Python bot-vs-bot competition arena for classic 3x3 Tic-Tac-Toe. Write a Python module implementing a single `main(board, symbol)` function, configure a matchup in `algo/algo.dat`, and pit algorithms against each other while benchmarking both win rate and average move latency.

## How It Works

1. The arena (`TicGen.py`) loads two bot modules from `algo/` (`.pyc` or `.py`) specified in `algo/algo.dat`.
2. It plays `N` automated matches between `X` (first bot) and `O` (second bot).
3. On every turn, the arena passes the current board state and the bot's symbol to the bot's `main()` function, measures execution time with `time.perf_counter()`, validates the move, and prints match results plus average move speed.

## Bot Specification

Every bot module placed inside `algo/` must define:

```python
def main(maydon: str, belgi: str) -> int:
    ...
```

### Parameters

- `maydon` (`str`): Current 3x3 board formatted as 3 lines of space-separated characters (`'.'` for empty, `'X'`, `'O'`):
  ```text
  . . .
  . . .
  . . .
  ```
- `belgi` (`str`): The bot's symbol — either `'X'` or `'O'`.

### Return Value

Return a two-digit `int` encoding `(row, col)` using 1-based indexing (`1..3`):

```text
    1 2 3
  1 . . .
  2 . . .
  3 . . .
```

- First digit = row (`1..3`)
- Second digit = column (`1..3`)
- Example: `33` places the symbol at row 3, column 3 (bottom-right).

### Disqualification Rules

A bot immediately forfeits the match if it:
- Returns coordinates outside `1..3`
- Attempts to play on an already occupied cell
- Raises an exception or returns an invalid type

## Project Structure

```text
TiC/
├── TicGen.py        # Match runner & latency benchmark
├── algo/
│   ├── algo.dat     # Matchup config: line 1 = X bot, line 2 = O bot, line 3 = rounds
│   ├── gpt.py       # Sample bot
│   ├── NN.py        # Sample bot
│   ├── OB.py        # Sample bot
│   └── unk.py       # Sample bot
├── compile.txt      # Optional Nuitka one-file build command
└── ttt.ico          # Application icon
```

## Quick Start

Requires Python 3.8+ (standard library only, no external dependencies).

```bash
python3 TicGen.py
```

To change the competing bots or number of rounds, edit `algo/algo.dat`:

```text
gpt
OB
10
```

## License

MIT License — see [LICENSE](LICENSE).
