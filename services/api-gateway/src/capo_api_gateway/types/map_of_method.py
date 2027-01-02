"""Generated from Smithy shape ``com.amazonaws.apigateway#MapOfMethod``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.method
    import capo_api_gateway.types.string

MapOfMethod: TypeAlias = dict[
    "capo_api_gateway.types.string.String", "capo_api_gateway.types.method.Method"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MapOfMethod:
    out: MapOfMethod = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_api_gateway.types.method

        out[key] = capo_api_gateway.types.method._deserialize_json(value)
    return out
