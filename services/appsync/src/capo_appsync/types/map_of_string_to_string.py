"""Generated from Smithy shape ``com.amazonaws.appsync#MapOfStringToString``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.string

MapOfStringToString: TypeAlias = dict[
    "capo_appsync.types.string.String", "capo_appsync.types.string.String"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MapOfStringToString:
    out: MapOfStringToString = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
