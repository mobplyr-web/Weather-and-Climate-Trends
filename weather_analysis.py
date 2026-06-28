"""
Weather & Climate Trends Analysis
-------------------------------------
A beginner/intermediate data analysis project using pandas and
matplotlib. It analyzes a year of (synthetic) daily weather data and
produces summary statistics plus several trend graphs.

What it does:
1. Loads weather_data.csv (date, temperature_c, precipitation_mm, humidity_pct).
2. Prints summary statistics (averages, extremes, total rainfall, heatwave days).
3. Generates and saves 3 charts as PNG files:
   - Monthly average temperature trend (line chart)
   - Monthly total precipitation (bar chart)
   - Temperature vs. humidity relationship (scatter plot)

Requirements:
    pip install pandas matplotlib

Run:
    python weather_analysis.py
"""

import pandas as pd
import matplotlib.pyplot as plt

HEATWAVE_THRESHOLD_C = 28


def load_data(path: str = "weather_data.csv") -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["date"])
    return df


def print_summary(df: pd.DataFrame):
    print("=" * 50)
    print("SUMMARY STATISTICS")
    print("=" * 50)
    print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")
    print(f"Average temperature: {df['temperature_c'].mean():.1f}C")
    print(f"Hottest day: {df.loc[df['temperature_c'].idxmax(), 'date'].date()} "
          f"({df['temperature_c'].max():.1f}C)")
    print(f"Coldest day: {df.loc[df['temperature_c'].idxmin(), 'date'].date()} "
          f"({df['temperature_c'].min():.1f}C)")
    print(f"Total precipitation: {df['precipitation_mm'].sum():,.1f} mm")
    print(f"Average humidity: {df['humidity_pct'].mean():.1f}%")

    heatwave_days = df[df["temperature_c"] >= HEATWAVE_THRESHOLD_C]
    print(f"\nDays at or above {HEATWAVE_THRESHOLD_C}C (heatwave threshold): "
          f"{len(heatwave_days)}")

    print("\nMonthly average temperature:")
    monthly_avg = df.set_index("date")["temperature_c"].resample("ME").mean().round(1)
    monthly_avg.index = monthly_avg.index.strftime("%B")
    print(monthly_avg)


def plot_temperature_trend(df: pd.DataFrame):
    monthly = df.set_index("date")["temperature_c"].resample("ME").mean()

    plt.figure(figsize=(10, 5))
    plt.plot(monthly.index, monthly.values, marker="o", color="darkorange")
    plt.title("Average Monthly Temperature")
    plt.xlabel("Month")
    plt.ylabel("Temperature (C)")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("monthly_temperature_trend.png")
    plt.close()
    print("\nSaved chart: monthly_temperature_trend.png")


def plot_precipitation(df: pd.DataFrame):
    monthly = df.set_index("date")["precipitation_mm"].resample("ME").sum()

    plt.figure(figsize=(10, 5))
    plt.bar(monthly.index.strftime("%b"), monthly.values, color="steelblue")
    plt.title("Total Monthly Precipitation")
    plt.xlabel("Month")
    plt.ylabel("Precipitation (mm)")
    plt.tight_layout()
    plt.savefig("monthly_precipitation.png")
    plt.close()
    print("Saved chart: monthly_precipitation.png")


def plot_temp_vs_humidity(df: pd.DataFrame):
    plt.figure(figsize=(8, 6))
    plt.scatter(df["temperature_c"], df["humidity_pct"], alpha=0.4, color="seagreen")
    plt.title("Temperature vs. Humidity")
    plt.xlabel("Temperature (C)")
    plt.ylabel("Humidity (%)")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("temperature_vs_humidity.png")
    plt.close()
    print("Saved chart: temperature_vs_humidity.png")


def main():
    df = load_data("weather_data.csv")
    print_summary(df)
    plot_temperature_trend(df)
    plot_precipitation(df)
    plot_temp_vs_humidity(df)
    print("\nDone! Check the .png chart files saved in this folder.")


if __name__ == "__main__":
    main()
