"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfApiStage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.api_stage

ListOfApiStage: TypeAlias = list["capo_api_gateway.types.api_stage.ApiStage"]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfApiStage) -> list:
    import capo_api_gateway.types.api_stage

    out: list = []
    for item in value:
        out.append(capo_api_gateway.types.api_stage._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ListOfApiStage:
    import capo_api_gateway.types.api_stage

    out: ListOfApiStage = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.api_stage._deserialize_json(item))
    return out
