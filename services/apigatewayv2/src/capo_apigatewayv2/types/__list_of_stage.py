"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#__listOfStage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.stage

__listOfStage: TypeAlias = list["capo_apigatewayv2.types.stage.Stage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfStage:
    import capo_apigatewayv2.types.stage

    out: __listOfStage = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apigatewayv2.types.stage._deserialize_json(item))
    return out
