"""Generated from Smithy shape ``com.amazonaws.imagebuilder#RegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.non_empty_string

RegionList: TypeAlias = list["capo_imagebuilder.types.non_empty_string.NonEmptyString"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RegionList:
    return [item for item in data if item is not None]
