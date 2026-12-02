import pandas as pd
import numpy as np

def analyze(records, criterion, filters=None):
    filters = filters or {}
    records = pd.DataFrame(records)

    records["MEAN_MOTION"] = pd.to_numeric(records["MEAN_MOTION"], errors="coerce")
    records = records[np.isfinite(records["MEAN_MOTION"]) & (records["MEAN_MOTION"] > 0)]
    records["INCLINATION"] = pd.to_numeric(records["INCLINATION"], errors="coerce")
    records = records[np.isfinite(records["INCLINATION"]) & (records["INCLINATION"] >= 0)]

    if filters.get("min_inclination") is not None:
        records = records[records["INCLINATION"] >= filters.get("min_inclination")]

    records = pd.concat([records["NORAD_CAT_ID"], records["OBJECT_NAME"], (1440/records["MEAN_MOTION"]).rename("PERIOD_MIN")], axis=1)

    if filters.get("min_period") is not None:
        records = records[records["PERIOD_MIN"] >= filters.get("min_period")]

    records = records[records["PERIOD_MIN"] <= criterion]
    records["PERIOD_MIN"] = records["PERIOD_MIN"].round(2)

    return records

def summarize(records, criterion, filters=None):
    filters = filters or {}
    records = pd.DataFrame(records)

    records["MEAN_MOTION"] = pd.to_numeric(records["MEAN_MOTION"], errors="coerce")
    records = records[np.isfinite(records["MEAN_MOTION"]) & (records["MEAN_MOTION"] > 0)]
    records["INCLINATION"] = pd.to_numeric(records["INCLINATION"], errors="coerce")
    records = records[np.isfinite(records["INCLINATION"]) & (records["INCLINATION"] >= 0)]

    if filters.get("min_inclination") is not None:
        records = records[records["INCLINATION"] >= filters.get("min_inclination")]

    records["PERIOD_MIN"] = 1440.0 / records["MEAN_MOTION"]

    if filters.get("min_period") is not None:
        records = records[1440/records["MEAN_MOTION"] >= filters.get("min_period")]

    records = records[records["PERIOD_MIN"] <= criterion]

    records["BIN_START_MIN"] = (np.floor(records["PERIOD_MIN"] / 10.0) * 10).astype(int)

    return records.groupby("BIN_START_MIN").size().reset_index(name="COUNT").sort_values("BIN_START_MIN").reset_index(drop=True)