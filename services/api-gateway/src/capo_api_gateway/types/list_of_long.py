"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfLong``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.long

ListOfLong: TypeAlias = list["capo_api_gateway.types.long.Long"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfLong:
    return [item for item in data if item is not None]
