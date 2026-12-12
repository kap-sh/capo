"""Generated from Smithy shape ``com.amazonaws.lambda#LayerStateFilter``."""

from typing import Literal, TypeAlias, cast

LayerStateFilter: TypeAlias = Literal[
    "None",
    "Active",
    "Deleting",
    "Failed",
    "Pending",
]


# --- restJson1 ser/de ---
def serialize_json(value: LayerStateFilter) -> str:
    return value


def deserialize_json(data: str) -> LayerStateFilter:
    return cast(LayerStateFilter, data)
