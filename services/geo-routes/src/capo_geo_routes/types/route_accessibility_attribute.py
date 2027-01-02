"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteAccessibilityAttribute``."""

from typing import Literal, TypeAlias

RouteAccessibilityAttribute: TypeAlias = Literal["Wheelchair",]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteAccessibilityAttribute) -> str:
    return value
