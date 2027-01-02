"""Generated from Smithy shape ``com.amazonaws.location#ArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.arn

ArnList: TypeAlias = list["capo_location.types.arn.Arn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ArnList:
    return [item for item in data if item is not None]
