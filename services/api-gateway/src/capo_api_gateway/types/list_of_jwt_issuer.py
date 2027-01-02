"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfJwtIssuer``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.jwt_issuer

ListOfJwtIssuer: TypeAlias = list["capo_api_gateway.types.jwt_issuer.JwtIssuer"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfJwtIssuer:
    import capo_api_gateway.types.jwt_issuer

    out: ListOfJwtIssuer = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.jwt_issuer._deserialize_json(item))
    return out
