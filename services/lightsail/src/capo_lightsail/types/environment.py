"""Generated from Smithy shape ``com.amazonaws.lightsail#Environment``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.string

Environment: TypeAlias = dict[
    "capo_lightsail.types.string.string", "capo_lightsail.types.string.string"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: Environment) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> Environment:
    out: Environment = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
