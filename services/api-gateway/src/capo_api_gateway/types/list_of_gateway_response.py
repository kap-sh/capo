"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfGatewayResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.gateway_response

ListOfGatewayResponse: TypeAlias = list[
    "capo_api_gateway.types.gateway_response.GatewayResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfGatewayResponse:
    import capo_api_gateway.types.gateway_response

    out: ListOfGatewayResponse = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.gateway_response._deserialize_json(item))
    return out
