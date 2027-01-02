"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfApiKey``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.api_key

ListOfApiKey: TypeAlias = list["capo_api_gateway.types.api_key.ApiKey"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfApiKey:
    import capo_api_gateway.types.api_key

    out: ListOfApiKey = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.api_key._deserialize_json(item))
    return out
