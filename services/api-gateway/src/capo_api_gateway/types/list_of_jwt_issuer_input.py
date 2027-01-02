"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfJwtIssuerInput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.jwt_issuer_input

ListOfJwtIssuerInput: TypeAlias = list[
    "capo_api_gateway.types.jwt_issuer_input.JwtIssuerInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfJwtIssuerInput) -> list:
    import capo_api_gateway.types.jwt_issuer_input

    out: list = []
    for item in value:
        out.append(capo_api_gateway.types.jwt_issuer_input._serialize_json(item))
    return out
