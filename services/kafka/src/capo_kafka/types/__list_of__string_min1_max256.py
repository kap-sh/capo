"""Generated from Smithy shape ``com.amazonaws.kafka#__listOf__stringMin1Max256``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.__string_min1_max256

__listOf__stringMin1Max256: TypeAlias = list[
    "capo_kafka.types.__string_min1_max256.__stringMin1Max256"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOf__stringMin1Max256) -> list:
    return list(value)
