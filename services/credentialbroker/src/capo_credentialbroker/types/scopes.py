"""Generated from Smithy shape ``com.amazonaws.credentialbroker#Scopes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_credentialbroker.types.scope_value

Scopes: TypeAlias = list["capo_credentialbroker.types.scope_value.ScopeValue"]


# --- restJson1 ser/de ---
def serialize_json(value: Scopes) -> list:
    return list(value)


def deserialize_json(data: list) -> Scopes:
    return [item for item in data if item is not None]
