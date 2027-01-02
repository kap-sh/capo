"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfRestApi``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.rest_api

ListOfRestApi: TypeAlias = list["capo_api_gateway.types.rest_api.RestApi"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfRestApi:
    import capo_api_gateway.types.rest_api

    out: ListOfRestApi = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.rest_api._deserialize_json(item))
    return out
