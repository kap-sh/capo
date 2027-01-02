"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfResource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.resource

ListOfResource: TypeAlias = list["capo_api_gateway.types.resource.Resource"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfResource:
    import capo_api_gateway.types.resource

    out: ListOfResource = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.resource._deserialize_json(item))
    return out
