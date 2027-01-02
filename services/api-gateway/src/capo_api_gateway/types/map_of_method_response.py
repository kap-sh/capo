"""Generated from Smithy shape ``com.amazonaws.apigateway#MapOfMethodResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.method_response
    import capo_api_gateway.types.string

MapOfMethodResponse: TypeAlias = dict[
    "capo_api_gateway.types.string.String",
    "capo_api_gateway.types.method_response.MethodResponse",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MapOfMethodResponse:
    out: MapOfMethodResponse = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_api_gateway.types.method_response

        out[key] = capo_api_gateway.types.method_response._deserialize_json(value)
    return out
