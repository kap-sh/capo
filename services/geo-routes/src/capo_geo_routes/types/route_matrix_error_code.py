"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteMatrixErrorCode``."""

from typing import Literal, TypeAlias, cast

RouteMatrixErrorCode: TypeAlias = Literal[
    "NoMatch",
    "NoMatchDestination",
    "NoMatchOrigin",
    "NoRoute",
    "OutOfBounds",
    "OutOfBoundsDestination",
    "OutOfBoundsOrigin",
    "Other",
    "Violation",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RouteMatrixErrorCode:
    return cast(RouteMatrixErrorCode, data)
