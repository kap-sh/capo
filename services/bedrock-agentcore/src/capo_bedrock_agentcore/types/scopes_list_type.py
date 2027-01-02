"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ScopesListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.scope_type

ScopesListType: TypeAlias = list["capo_bedrock_agentcore.types.scope_type.ScopeType"]


# --- restJson1 ser/de ---
def _serialize_json(value: ScopesListType) -> list:
    return list(value)
