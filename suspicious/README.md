# Cybersecurity Suspicious Web Threat Interaction

This project analyzes network traffic logs for suspicious web interactions using Python.

## Features

- Loads and summarizes suspicious activity from AWS CloudWatch logs (CSV)
- Reports top suspicious source IPs, countries, bytes transferred, and event trends
- Visualizes attack statistics
- Modular code for easy enhancement

## Setup

1. Install dependencies:
    ```sh
    pip install -r requirements.txt
    ```
2. Place your `CloudWatch_Traffic_Web_Attack.csv` in the project root.

## Usage

- Analyze & report:
    ```sh
    python analyze.py
    ```
- Visualize trends:
    ```sh
    python visualize.py
    ```

## Files

- `analyze.py` – Main analysis and reporting
- `visualize.py` – Plots event trends and top offenders
- `utils.py` – Shared data load and helper functions