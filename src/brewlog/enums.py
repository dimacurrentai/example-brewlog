"""The closed sets of values brewlog persists.

Both enums are stored in the log by their ``value`` string, never by name or
position, so members can be reordered but a value must not be renamed.
"""
from enum import Enum


class BrewMethod(Enum):
    POUR_OVER = "pour_over"
    FRENCH_PRESS = "french_press"
    ESPRESSO = "espresso"
    AEROPRESS = "aeropress"


class Roast(Enum):
    LIGHT = "light"
    MEDIUM = "medium"
    DARK = "dark"


# What `brewlog add` logs when --roast is not given.
DEFAULT_ROAST = Roast.MEDIUM
