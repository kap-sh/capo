"""Generated from Smithy shape ``com.amazonaws.batch#ParametersMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.string

ParametersMap: TypeAlias = dict[
    "capo_batch.types.string.String", "capo_batch.types.string.String"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ParametersMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> ParametersMap:
    out: ParametersMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
