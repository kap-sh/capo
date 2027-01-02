"""Generated from Smithy shape ``com.amazonaws.frauddetector#MapOfStrings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.string

MapOfStrings: TypeAlias = dict[
    "capo_frauddetector.types.string.string", "capo_frauddetector.types.string.string"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MapOfStrings:
    out: MapOfStrings = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
