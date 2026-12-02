import pandas as pd

def analyze(records, criterion, filters=None):
    filters = filters or {}
    records = pd.DataFrame(records)

    if filters.get("min_inclination") is not None:
        records = records[records["INCLINATION"] >= filters.get("min_inclination")]

    records = records[records["MEAN_MOTION"] > 0]
    records = pd.concat([records["NORAD_CAT_ID"], records["OBJECT_NAME"], (1440/records["MEAN_MOTION"]).rename("PERIOD_MIN")], axis=1)

    if filters.get("min_period") is not None:
        records = records[records["PERIOD_MIN"] >= filters.get("min_period")]

    records = records[records["PERIOD_MIN"] <= criterion]
    records["PERIOD_MIN"] = records["PERIOD_MIN"].round(2)

    return records

def summarize(records, criterion, filters=None):
    """Zwróć podsumowanie dla podanego kryterium i filtrów."""
    raise NotImplementedError