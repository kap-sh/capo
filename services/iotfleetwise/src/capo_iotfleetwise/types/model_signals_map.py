"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#ModelSignalsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.string

ModelSignalsMap: TypeAlias = dict[
    "capo_iotfleetwise.types.string.string", "capo_iotfleetwise.types.string.string"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(input_to_serialize: ModelSignalsMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
