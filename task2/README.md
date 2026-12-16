# Expense Tracker

A command-line Python script where the user enters expense amounts one at a time. It adds them up and prints the final total when the user types `quit`.

## Description

Expense Tracker is a simple terminal program that helps you keep a running total of what you spend. Type an amount, press Enter, and the program shows your updated total. When you're finished, type `quit` to see your final total.

It also handles mistakes: if you type something that isn't a number, it prints `Invalid Data` and lets you try again instead of crashing.

## Features

- Add expenses one at a time
- Shows a running total after every entry
- Input validation with `try`/`except` (no crashes on bad input)
- Prints the final total when you type `quit`
- No external libraries needed

## Prerequisites

- [Python 3](https://www.python.org/downloads/) installed on your computer
- A terminal (Command Prompt, PowerShell, Terminal, or the VS Code terminal)

## How to Run

1. Clone the repository (replace `<your-username>` and `<repo-name>` with your own):

   ```bash
   git clone https://github.com/<your-username>/<repo-name>.git
   ```

2. Move into the project folder:

   ```bash
   cd <repo-name>
   ```

3. Start the program:

   ```bash
   python expense_tracker.py
   ```

   > On some systems use `python3` instead of `python`.

## Example Usage

```
Enter expense (or 'quit'): 50
Running total: 50
Enter expense (or 'quit'): 120
Running total: 170
Enter expense (or 'quit'): abc
Invalid Data
Enter expense (or 'quit'): quit
FINAL TOTAL: 170
```

## Future Improvements

- Support decimal amounts (e.g. 12.50)
- Add expense categories (food, transport, etc.)
- Save expenses to a file so they persist between runs

## Author

**Godfrey** — [GitHub](https://github.com/godfrey-scwt)

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
