"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#SparkProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.spark_property_key
    import capo_cleanroomsml.types.spark_property_value

SparkProperties: TypeAlias = dict[
    "capo_cleanroomsml.types.spark_property_key.SparkPropertyKey",
    "capo_cleanroomsml.types.spark_property_value.SparkPropertyValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: SparkProperties) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> SparkProperties:
    out: SparkProperties = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
