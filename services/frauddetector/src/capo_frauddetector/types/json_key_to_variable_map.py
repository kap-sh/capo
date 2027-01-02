"""Generated from Smithy shape ``com.amazonaws.frauddetector#JsonKeyToVariableMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.string

JsonKeyToVariableMap: TypeAlias = dict[
    "capo_frauddetector.types.string.string", "capo_frauddetector.types.string.string"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: JsonKeyToVariableMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> JsonKeyToVariableMap:
    out: JsonKeyToVariableMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
