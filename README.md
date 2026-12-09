# Datheon Python Programming Internship – Task Portfolio

This repository contains four Python mini-projects prepared from the Datheon task catalogue.

## Tasks

| Task | Project | Main file | Description |
|---|---|---|---|
| 1 | Hangman Word Guessing Game | `task1_hangman/hangman.py` | Console word game with ASCII gallows, six incorrect attempts, and duplicate-guess protection. |
| 2 | Stock Portfolio Performance Tracker | `task2_stock_portfolio/portfolio.py` | Calculates invested value, current value, profit/loss and percentage; saves a CSV summary. |
| 3 | Automated File Organizer & Cleanup Utility | `task3_file_organizer/organizer.py` | Sorts files into folders by extension, avoids overwrites, handles errors and logs activity. |
| 4 | Rule-Based Interactive Terminal Assistant / Chatbot | `task4_rule_based_chatbot/chatbot.py` | Matches keywords and regular expressions to FAQ intents and provides fallback responses. |

## Requirements

- Python 3.8 or later
- No external packages are required. The projects use Python standard-library modules.

## Folder Structure

```text
Datheon_Python_Programming_Internship/
├── README.md
├── task1_hangman/
│   └── hangman.py
├── task2_stock_portfolio/
│   ├── portfolio.py
│   └── sample_stock_prices.csv
├── task3_file_organizer/
│   └── organizer.py
└── task4_rule_based_chatbot/
    ├── chatbot.py
    └── faq.json
```

## Run the Projects

Open a terminal in the repository's main folder and run the required command.

### Task 1 – Hangman

```bash
python task1_hangman/hangman.py
```

### Task 2 – Stock Portfolio Tracker

```bash
python task2_stock_portfolio/portfolio.py
```

The included CSV contains sample prices for demonstration. These are sample values, not live market quotes. You can edit `sample_stock_prices.csv` or enter a current price manually when prompted. The generated `portfolio_summary.csv` is saved in the Task 2 folder.

### Task 3 – File Organizer

Preview the changes first:

```bash
python task3_file_organizer/organizer.py "C:/Users/YourName/Downloads" --dry-run
```

Run the organizer after checking the preview:

```bash
python task3_file_organizer/organizer.py "C:/Users/YourName/Downloads"
```

If no folder is supplied, the script uses the current user's Downloads folder. It creates category folders and an `organizer.log` file inside the selected folder. Back up important files and use `--dry-run` before the first actual run.

### Task 4 – Rule-Based Chatbot

```bash
python task4_rule_based_chatbot/chatbot.py
```

Try questions such as:
- What are your business hours?
- Do you offer delivery?
- What is your return policy?
- Which payment methods are available?

Type `bye`, `exit`, or `quit` to close the chatbot. Edit `faq.json` to add more intents, keywords, and responses.

## Notes

- Task 2 uses a supplied sample ticker-price CSV and also allows manual current-price entry; it does not fetch live stock prices.
- Task 4 is a rule-based chatbot, not an AI or machine-learning chatbot.
- Run Task 3 with `--dry-run` first to preview file movements.
- Generated output files (such as `portfolio_summary.csv` and `organizer.log`) are created when the corresponding program runs.

## Expected Deliverables

- `hangman.py` – executable console game.
- `portfolio.py` – portfolio calculations and CSV report.
- `organizer.py` – automated directory sorting with logging.
- `chatbot.py` – interactive FAQ chatbot with fallback handling.
