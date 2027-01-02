"""Generated from Smithy shape ``com.amazonaws.imagebuilder#NonEmptyStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.non_empty_string

NonEmptyStringList: TypeAlias = list[
    "capo_imagebuilder.types.non_empty_string.NonEmptyString"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NonEmptyStringList:
    return [item for item in data if item is not None]
