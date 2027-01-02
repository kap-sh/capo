"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfModel``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.model

ListOfModel: TypeAlias = list["capo_api_gateway.types.model.Model"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfModel:
    import capo_api_gateway.types.model

    out: ListOfModel = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.model._deserialize_json(item))
    return out
