"""Independent unit conversions; temperatures and deltas are distinct."""
from dataclasses import dataclass
from enum import StrEnum

CONF_TEMPERATURE_UNIT = "temperature_unit"

class UnitOfTemperature(StrEnum):
    CELSIUS = "°C"
    FAHRENHEIT = "°F"
    KELVIN = "K"

class UnitOfPressure(StrEnum):
    PA = "Pa"
    KPA = "kPa"
    HPA = "hPa"
    MBAR = "mbar"
    BAR = "bar"
    INHG = "inHg"
    MMHG = "mmHg"
    PSI = "psi"

class TemperatureConverter:
    @staticmethod
    def convert(value: float, from_unit: str, to_unit: str) -> float:
        source, target = UnitOfTemperature(from_unit), UnitOfTemperature(to_unit)
        if source == target:
            return value
        c = (value - 32) * 5 / 9 if source == UnitOfTemperature.FAHRENHEIT else value - 273.15 if source == UnitOfTemperature.KELVIN else value
        return c * 9 / 5 + 32 if target == UnitOfTemperature.FAHRENHEIT else c + 273.15 if target == UnitOfTemperature.KELVIN else c

class TemperatureDeltaConverter:
    @staticmethod
    def convert(value: float, from_unit: str, to_unit: str) -> float:
        source, target = UnitOfTemperature(from_unit), UnitOfTemperature(to_unit)
        if source == target:
            return value
        c = value * 5 / 9 if source == UnitOfTemperature.FAHRENHEIT else value
        return c * 9 / 5 if target == UnitOfTemperature.FAHRENHEIT else c

class PressureConverter:
    @staticmethod
    def convert(value: float, from_unit: str, to_unit: str) -> float:
        factors = {"Pa": 1, "kPa": 1000, "hPa": 100, "mbar": 100, "bar": 100000, "inHg": 3386.389, "mmHg": 133.322387415, "psi": 6894.757293168}
        return value * factors[from_unit] / factors[to_unit]

@dataclass(frozen=True, slots=True)
class UnitSystem:
    temperature_unit: UnitOfTemperature

METRIC_SYSTEM = UnitSystem(UnitOfTemperature.CELSIUS)
US_CUSTOMARY_SYSTEM = UnitSystem(UnitOfTemperature.FAHRENHEIT)
