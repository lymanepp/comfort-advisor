"""Portable hourly weather forecast schema (temperature in selected units)."""
from typing import NotRequired, TypedDict

ATTR_FORECAST_TIME = "datetime"
ATTR_FORECAST_TEMP = "temperature"
ATTR_FORECAST_HUMIDITY = "humidity"
ATTR_FORECAST_DEW_POINT = "dew_point"

class Forecast(TypedDict):
    datetime: str
    temperature: float
    humidity: float
    dew_point: NotRequired[float]
