"""Generated from Smithy shape ``com.amazonaws.ssooidc#GrantTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_oidc.types.grant_type

GrantTypes: TypeAlias = list["capo_sso_oidc.types.grant_type.GrantType"]


# --- restJson1 ser/de ---
def _serialize_json(value: GrantTypes) -> list:
    return list(value)
