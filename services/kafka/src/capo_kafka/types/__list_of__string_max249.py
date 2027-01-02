"""Generated from Smithy shape ``com.amazonaws.kafka#__listOf__stringMax249``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.__string_max249

__listOf__stringMax249: TypeAlias = list[
    "capo_kafka.types.__string_max249.__stringMax249"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOf__stringMax249) -> list:
    return list(value)


def _deserialize_json(data: list) -> __listOf__stringMax249:
    return [item for item in data if item is not None]
