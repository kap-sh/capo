"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfStage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.stage

ListOfStage: TypeAlias = list["capo_api_gateway.types.stage.Stage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfStage:
    import capo_api_gateway.types.stage

    out: ListOfStage = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.stage._deserialize_json(item))
    return out
