"""Generated from Smithy shape ``com.amazonaws.geoplaces#PlaceAttribute``."""

from typing import Literal, TypeAlias, cast

PlaceAttribute: TypeAlias = Literal["DriveThrough",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PlaceAttribute:
    return cast(PlaceAttribute, data)
