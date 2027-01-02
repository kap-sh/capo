"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#ConnectorConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__string

ConnectorConfiguration: TypeAlias = dict[
    "capo_kafkaconnect.types.__string.__string",
    "capo_kafkaconnect.types.__string.__string",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ConnectorConfiguration) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> ConnectorConfiguration:
    out: ConnectorConfiguration = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
