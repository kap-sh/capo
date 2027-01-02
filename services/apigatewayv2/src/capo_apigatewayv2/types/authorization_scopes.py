"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#AuthorizationScopes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.string_with_length_between1_and64

AuthorizationScopes: TypeAlias = list[
    "capo_apigatewayv2.types.string_with_length_between1_and64.StringWithLengthBetween1And64"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AuthorizationScopes) -> list:
    return list(value)


def _deserialize_json(data: list) -> AuthorizationScopes:
    return [item for item in data if item is not None]
