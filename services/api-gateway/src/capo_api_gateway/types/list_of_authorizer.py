"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfAuthorizer``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.authorizer

ListOfAuthorizer: TypeAlias = list["capo_api_gateway.types.authorizer.Authorizer"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfAuthorizer:
    import capo_api_gateway.types.authorizer

    out: ListOfAuthorizer = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.authorizer._deserialize_json(item))
    return out
