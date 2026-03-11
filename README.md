# FedEx Route Performance Analysis

This project analyzes FedEx shipment data to identify the most delay-prone and most reliable shipping routes. It uses Python, pandas, and seaborn/matplotlib to compute per-route performance metrics and visualize route reliability.

The main script, `main.py`, reads a CSV file of shipment records, aggregates performance metrics by route, and produces several plots to help understand where delays are concentrated.

---

## Features

- **Data cleaning**
  - Loads shipment data from `fedex.csv` (sampled to the first 100,000 rows).
  - Drops rows with missing values in key columns:
    - `Actual_Shipment_Time`
    - `Shipment_Delay`
    - `Delivery_Status`

- **Route creation**
  - Constructs a `Route` column by combining:
    - `Source`
    - `Destination`
  - Example: `NYC-LAX`.

- **Per-route metrics**
  - Groups shipments by `Route` and computes:
    - `shipment_count`: total number of shipments on the route.
    - `avg_delay_min`: average shipment delay in minutes.
    - `delay_rate`: fraction of shipments that are delayed (based on `Delivery_Status`).

- **Filtering**
  - Keeps only routes with at least **100 shipments** to focus on statistically meaningful routes.

- **Visualizations**
  - **Top 10 most delay-prone routes** (highest `delay_rate`) as a bar chart.
  - **Top 10 most reliable routes** (lowest `delay_rate`) as a bar chart.
  - **Scatter plot** of:
    - x-axis: `avg_delay_min`
    - y-axis: `delay_rate`
    - point size: `shipment_count`
    - Shows the relationship between average delay, delay rate, and volume.

---

## Project Structure

- `main.py` – main analysis and visualization script.
- `fedex.csv` – **large source data file (not included in the GitHub repo)**.
- `README.md` – project documentation (this file).

> **Note:** Because `fedex.csv` is large (over 200 MB), it is not pushed to GitHub. You should keep it locally or in external storage and reference it from there.

---

## Requirements

- Python 3.8+
- Recommended packages:
  - `pandas`
  - `matplotlib`
  - `seaborn`

You can install the dependencies with:

```bash
pip install pandas matplotlib seaborn