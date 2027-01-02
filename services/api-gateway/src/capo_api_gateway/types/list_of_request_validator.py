"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfRequestValidator``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.request_validator

ListOfRequestValidator: TypeAlias = list[
    "capo_api_gateway.types.request_validator.RequestValidator"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfRequestValidator:
    import capo_api_gateway.types.request_validator

    out: ListOfRequestValidator = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.request_validator._deserialize_json(item))
    return out
