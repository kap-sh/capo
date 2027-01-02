"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteRentalAfterTravelStepType``."""

from typing import Literal, TypeAlias, cast

RouteRentalAfterTravelStepType: TypeAlias = Literal["Park",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RouteRentalAfterTravelStepType:
    return cast(RouteRentalAfterTravelStepType, data)
