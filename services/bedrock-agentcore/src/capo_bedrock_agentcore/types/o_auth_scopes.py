"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#OAuthScopes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.o_auth_scope

OAuthScopes: TypeAlias = list["capo_bedrock_agentcore.types.o_auth_scope.OAuthScope"]


# --- restJson1 ser/de ---
def _serialize_json(value: OAuthScopes) -> list:
    return list(value)
