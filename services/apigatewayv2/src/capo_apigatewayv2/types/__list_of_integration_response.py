"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#__listOfIntegrationResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.integration_response

__listOfIntegrationResponse: TypeAlias = list[
    "capo_apigatewayv2.types.integration_response.IntegrationResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfIntegrationResponse:
    import capo_apigatewayv2.types.integration_response

    out: __listOfIntegrationResponse = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apigatewayv2.types.integration_response._deserialize_json(item))
    return out
