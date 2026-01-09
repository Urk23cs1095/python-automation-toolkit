# Python Automation Toolkit

A robust and modular Python automation suite designed to streamline file organization, data extraction, and report generation tasks. This toolkit also includes a scheduling feature for daily automated execution.

## Features

- **File Organization**: Automatically sorts files in `data/input` into subdirectories based on their file extensions (e.g., `csv`, `xlsx`).
- **Data Extraction**: Safely loads and consolidates data from CSV and Excel files using `pandas`.
- **Report Generation**: Generates statistical summaries of the processed data and saves them to `data/output/report.csv`.
- **Scheduler**: Supports daily automated runs (default 09:00 AM) or immediate execution.
- **Logging**: Comprehensive logging to `logs/automation.log` for monitoring and debugging.

## Technologies Used

- **Python 3.12+**
- **Pandas**: For data manipulation and analysis.
- **OpenPyXL**: For reading/writing Excel files.
- **Schedule**: For job scheduling.
- **Standard Libraries**: `os`, `shutil`, `logging`, `pathlib`, `argparse`.

## Folder Structure

```
python-automation-toolkit/
├── main.py                 # Entry point
├── requirements.txt        # Dependencies
├── README.md               # Documentation
├── automation/             # Core modules
│   ├── data_extractor.py
│   ├── file_organizer.py
│   ├── report_generator.py
│   └── scheduler.py
├── data/
│   ├── input/              # Place raw files here
│   └── output/             # Generated reports appear here
└── logs/
    └── automation.log      # Execution logs
```

## How to Run

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run Immediately**:
    Process files currently in `data/input`:
    ```bash
    python main.py
    ```

3.  **Run with Scheduler**:
    Start the daily scheduler (runs at 09:00 AM):
    ```bash
    python main.py --schedule
    ```

## Use Cases

- **Daily Data Dump Processing**: Drop raw exports into `data/input` and get a consolidated summary report automatically.
- **File Cleanup**: Organize cluttered download folders by extension.
- **Automated Reporting**: Schedule the tool to run on a server for daily status updates.

## Error Handling

The toolkit is designed to be resilient:
- Skips invalid files without crashing.
- Logs all errors for review.
- Handles empty directories gracefully.
