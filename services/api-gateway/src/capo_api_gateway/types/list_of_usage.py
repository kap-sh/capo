"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfUsage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_long

ListOfUsage: TypeAlias = list["capo_api_gateway.types.list_of_long.ListOfLong"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfUsage:
    import capo_api_gateway.types.list_of_long

    out: ListOfUsage = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.list_of_long._deserialize_json(item))
    return out
