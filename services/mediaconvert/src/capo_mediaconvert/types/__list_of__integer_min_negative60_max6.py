"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOf__integerMinNegative60Max6``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min_negative60_max6

__listOf__integerMinNegative60Max6: TypeAlias = list[
    "capo_mediaconvert.types.__integer_min_negative60_max6.__integerMinNegative60Max6"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOf__integerMinNegative60Max6) -> list:
    return list(value)


def _deserialize_json(data: list) -> __listOf__integerMinNegative60Max6:
    return [item for item in data if item is not None]
