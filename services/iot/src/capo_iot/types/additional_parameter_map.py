"""Generated from Smithy shape ``com.amazonaws.iot#AdditionalParameterMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.attribute_key
    import capo_iot.types.value

AdditionalParameterMap: TypeAlias = dict[
    "capo_iot.types.attribute_key.AttributeKey", "capo_iot.types.value.Value"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: AdditionalParameterMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> AdditionalParameterMap:
    out: AdditionalParameterMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
