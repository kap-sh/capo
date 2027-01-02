"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#__listOfIntegration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.integration

__listOfIntegration: TypeAlias = list["capo_apigatewayv2.types.integration.Integration"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfIntegration:
    import capo_apigatewayv2.types.integration

    out: __listOfIntegration = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apigatewayv2.types.integration._deserialize_json(item))
    return out
