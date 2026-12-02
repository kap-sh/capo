"""Generated from Smithy shape ``com.amazonaws.kafka#__mapOf__integer``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.__integer
    import capo_kafka.types.__string

__mapOf__integer: TypeAlias = dict[
    "capo_kafka.types.__string.__string", "capo_kafka.types.__integer.__integer"
]


# --- restJson1 ser/de ---
def serialize_json(input_to_serialize: __mapOf__integer) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def deserialize_json(data: dict) -> __mapOf__integer:
    out: __mapOf__integer = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
