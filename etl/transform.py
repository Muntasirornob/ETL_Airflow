import pandas as pd
from typing import Any


def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return a cleaned copy of sales dataframe:
    - parse `date` robustly (invalid -> NaT)
    - normalize `promotion_flag` to boolean (missing -> False)
    - coerce `unit_sales` to numeric then to nullable Int64
    """
    df = df.copy()

    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce", infer_datetime_format=True)

    if "promotion_flag" in df.columns:
        df["promotion_flag"] = df["promotion_flag"].fillna(False).apply(lambda x: bool(x))
    else:
        df["promotion_flag"] = False

    if "unit_sales" in df.columns:
        df["unit_sales"] = pd.to_numeric(df["unit_sales"], errors="coerce").fillna(0).astype("Int64")
    else:
        df["unit_sales"] = pd.Series(dtype="Int64")

    return df


def merge_sales_weather(sales_df: pd.DataFrame, weather_df: pd.DataFrame) -> pd.DataFrame:
    """
    Ensure date columns are datetimes and left-join sales with weather on `date`.
    Only includes weather columns `temp` and `humidity` if present.
    """
    sales = sales_df.copy()
    weather = weather_df.copy()

    if "date" in sales.columns:
        sales["date"] = pd.to_datetime(sales["date"], errors="coerce", infer_datetime_format=True)
    if "date" in weather.columns:
        weather["date"] = pd.to_datetime(weather["date"], errors="coerce", infer_datetime_format=True)

    weather_cols = [c for c in ("date", "temp", "humidity") if c in weather.columns]
    merged = sales.merge(weather[weather_cols], how="left", on="date")

    return merged
# ...existing code...