"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#OAuthScopes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.o_auth_scope

OAuthScopes: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.o_auth_scope.OAuthScope"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OAuthScopes) -> list:
    return list(value)


def _deserialize_json(data: list) -> OAuthScopes:
    return [item for item in data if item is not None]
