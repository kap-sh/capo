"""Generated from Smithy shape ``com.amazonaws.georoutes#SideOfStreetMatchingStrategy``."""

from typing import Literal, TypeAlias

SideOfStreetMatchingStrategy: TypeAlias = Literal[
    "AnyStreet",
    "DividedStreetOnly",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SideOfStreetMatchingStrategy) -> str:
    return value
