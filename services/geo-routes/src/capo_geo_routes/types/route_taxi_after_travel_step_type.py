"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTaxiAfterTravelStepType``."""

from typing import Literal, TypeAlias, cast

RouteTaxiAfterTravelStepType: TypeAlias = Literal["Park",]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> RouteTaxiAfterTravelStepType:
    return cast(RouteTaxiAfterTravelStepType, data)
