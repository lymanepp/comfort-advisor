"""Tests specific to the portable package."""
from datetime import UTC, datetime, timedelta

import pytest

from comfort_advisor import ComfortCalculator, Input, Calculated, US_CUSTOMARY_SYSTEM
from comfort_advisor.units import TemperatureConverter, TemperatureDeltaConverter, PressureConverter


def test_conversions():
    assert TemperatureConverter.convert(32, '°F', '°C') == 0
    assert TemperatureConverter.convert(273.15, 'K', '°F') == 32
    assert TemperatureDeltaConverter.convert(9, '°F', '°C') == 5
    assert PressureConverter.convert(101325, 'Pa', 'kPa') == pytest.approx(101.325)


def test_injected_clock():
    now = datetime(2026, 1, 1, tzinfo=UTC)
    calc = ComfortCalculator(US_CUSTOMARY_SYSTEM, {
        'temperature_unit': '°F', 'simmer_index_min': 70, 'simmer_index_max': 85,
        'dew_point_max': 60, 'humidity_max': 95, 'pollen_max': 2,
    }, clock=lambda: now)
    for key, value in [(Input.INDOOR_TEMPERATURE, 77), (Input.INDOOR_HUMIDITY, 50),
                       (Input.OUTDOOR_TEMPERATURE, 72), (Input.OUTDOOR_HUMIDITY, 40)]:
        calc.update_input(key, value)
    calc.update_input(Input.FORECAST, [{'datetime': (now + timedelta(hours=i)).isoformat(), 'temperature': 72, 'humidity': 40} for i in (1, 2)])
    assert calc.refresh_state()
    assert calc.get_calculated(Calculated.CAN_OPEN_WINDOWS) is True
    assert calc.expires_at == now + timedelta(hours=1)
    assert not calc.refresh_state()
    now += timedelta(hours=1)
    assert calc.refresh_state()
    assert calc.expires_at == now + timedelta(hours=1)
