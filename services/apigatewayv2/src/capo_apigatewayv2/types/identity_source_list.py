"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#IdentitySourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string

IdentitySourceList: TypeAlias = list["capo_apigatewayv2.types.__string.__string"]


# --- restJson1 ser/de ---
def _serialize_json(value: IdentitySourceList) -> list:
    return list(value)


def _deserialize_json(data: list) -> IdentitySourceList:
    return [item for item in data if item is not None]
