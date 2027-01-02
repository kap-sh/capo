"""Generated from Smithy shape ``com.amazonaws.appflow#OAuthScopeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.o_auth_scope

OAuthScopeList: TypeAlias = list["capo_appflow.types.o_auth_scope.OAuthScope"]


# --- restJson1 ser/de ---
def _serialize_json(value: OAuthScopeList) -> list:
    return list(value)


def _deserialize_json(data: list) -> OAuthScopeList:
    return [item for item in data if item is not None]
