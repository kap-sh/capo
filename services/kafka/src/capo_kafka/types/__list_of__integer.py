"""Generated from Smithy shape ``com.amazonaws.kafka#__listOf__integer``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.__integer

__listOf__integer: TypeAlias = list["capo_kafka.types.__integer.__integer"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOf__integer:
    return [item for item in data if item is not None]
