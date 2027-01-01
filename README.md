# Coffee Shop Sales: Pipeline and Forecast

[View the live dashboard](https://claude.ai/artifact/5UY4cCPWHRnLqRiQQbBdZN)

Sample sales data from three coffee stores, January to June 2023.

## What it does
`coffee_pipeline.py` loads the data, cleans product names, checks for bad rows,
totals daily revenue and forecasts June.

## Results
Trained on January to May, tested on June.

| Method | Average daily error |
|---|---|
| Baseline (recent average) | $591 (10.3%) |
| Trend + day of week | $444 (8.0%) |

## Limits
Only six months of data and one test month, so seasonal patterns are unknown.

## Privacy
The data used has no customer names or contact details.

## How to run
Put `Coffee_Shop_Sales_2_.xlsx` in the same folder, then:

    pip install pandas numpy openpyxl
    python coffee_pipeline.py

Built with help from AI (Claude).
