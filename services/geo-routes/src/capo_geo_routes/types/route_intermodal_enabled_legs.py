"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteIntermodalEnabledLegs``."""

from typing import Literal, TypeAlias

RouteIntermodalEnabledLegs: TypeAlias = Literal[
    "FirstLeg",
    "LastLeg",
    "EntireRoute",
    "None",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteIntermodalEnabledLegs) -> str:
    return value
