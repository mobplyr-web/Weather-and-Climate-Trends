# Weather & Climate Trends Analysis

A beginner/intermediate data analysis project using `pandas` and
`matplotlib` to analyze a year of daily weather data and visualize
seasonal trends.

## What it does
- Loads a year of daily temperature, precipitation, and humidity data.
- Prints summary statistics: average temperature, hottest/coldest day,
  total rainfall, average humidity, and number of "heatwave" days.
- Generates and saves 3 charts as PNG files:
  - `monthly_temperature_trend.png` — average temperature per month
  - `monthly_precipitation.png` — total rainfall per month
  - `temperature_vs_humidity.png` — scatter plot showing how
    temperature and humidity relate to each other

## Files
- `weather_analysis.py` — main script
- `weather_data.csv` — synthetic dataset (365 days of weather data with
  a realistic seasonal temperature curve)

## Requirements
```bash
pip install pandas matplotlib
```

## How to run
```bash
python weather_analysis.py
```
After it runs, check the folder for the 3 new `.png` chart files.

## Notes & next steps
- `weather_data.csv` is synthetic (built with a seasonal sine-wave
  temperature curve plus random daily noise) so you can run this
  project instantly with no external data needed.
- Ideas to extend this project:
  - Swap in real historical weather data for your city (many national
    weather services and NOAA offer free historical CSV downloads)
  - Add a rolling 7-day average temperature line to smooth out noise
  - Compare multiple years once you have more than one year of data
  - Calculate and plot a simple correlation coefficient between
    precipitation and humidity
