"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#NamespacesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.namespace

NamespacesList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.namespace.Namespace"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NamespacesList) -> list:
    return list(value)


def _deserialize_json(data: list) -> NamespacesList:
    return [item for item in data if item is not None]
