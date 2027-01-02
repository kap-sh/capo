"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTransitIntermediateStopAttribute``."""

from typing import Literal, TypeAlias, cast

RouteTransitIntermediateStopAttribute: TypeAlias = Literal[
    "NoEntry",
    "NoExit",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RouteTransitIntermediateStopAttribute:
    return cast(RouteTransitIntermediateStopAttribute, data)
