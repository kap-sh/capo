"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteRentalMode``."""

from typing import Literal, TypeAlias, cast

RouteRentalMode: TypeAlias = Literal[
    "All",
    "Car",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteRentalMode) -> str:
    return value


def _deserialize_json(data: str) -> RouteRentalMode:
    return cast(RouteRentalMode, data)
