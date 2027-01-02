"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#__listOfModel``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.model

__listOfModel: TypeAlias = list["capo_apigatewayv2.types.model.Model"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfModel:
    import capo_apigatewayv2.types.model

    out: __listOfModel = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apigatewayv2.types.model._deserialize_json(item))
    return out
