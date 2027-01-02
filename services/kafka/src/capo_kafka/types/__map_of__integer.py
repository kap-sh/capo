"""Generated from Smithy shape ``com.amazonaws.kafka#__mapOf__integer``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.__integer
    import capo_kafka.types.__string

__mapOf__integer: TypeAlias = dict[
    "capo_kafka.types.__string.__string", "capo_kafka.types.__integer.__integer"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> __mapOf__integer:
    out: __mapOf__integer = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
