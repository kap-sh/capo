"""Generated from Smithy shape ``com.amazonaws.macie2#Unit``."""

from typing import Literal, TypeAlias, cast

Unit: TypeAlias = Literal["TERABYTES",]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> Unit:
    return cast(Unit, data)
