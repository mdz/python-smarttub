import logging

from smarttub import SpaLight
from smarttub.api import ApiEnum


Color = ApiEnum("Color", "RED GREEN")


def test_from_api_known_value():
    assert Color.from_api("RED") is Color.RED
    assert Color.RED.is_known


def test_from_api_unknown_value(caplog):
    with caplog.at_level(logging.WARNING):
        purple = Color.from_api("PURPLE")

    assert isinstance(purple, Color)
    assert purple.name == "PURPLE"
    assert not purple.is_known
    assert purple != Color.RED
    assert "Unrecognized Color value from API: 'PURPLE'" in caplog.text


def test_from_api_unknown_value_is_stable(caplog):
    first = Color.from_api("BLUE")
    caplog.clear()
    with caplog.at_level(logging.WARNING):
        second = Color.from_api("BLUE")

    assert first is second
    assert first == second
    # only warn the first time a given value is seen
    assert caplog.text == ""


def test_unknown_values_are_not_choices():
    Color.from_api("ORANGE")

    assert list(Color) == [Color.RED, Color.GREEN]
    assert "ORANGE" not in Color.__members__


def test_unknown_values_are_per_enum():
    Other = ApiEnum("Other", "A")

    assert Color.from_api("SAME") is not Other.from_api("SAME")
    assert isinstance(Other.from_api("SAME"), Other)


def test_unknown_light_mode_is_not_offered():
    mode = SpaLight.LightMode.from_api("SOME_NEW_MODE")

    assert mode not in list(SpaLight.LightMode)
    assert mode.name == "SOME_NEW_MODE"
