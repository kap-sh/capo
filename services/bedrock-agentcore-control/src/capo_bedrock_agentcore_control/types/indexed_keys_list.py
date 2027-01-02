"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#IndexedKeysList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.indexed_key

IndexedKeysList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.indexed_key.IndexedKey"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IndexedKeysList) -> list:
    import capo_bedrock_agentcore_control.types.indexed_key

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore_control.types.indexed_key._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> IndexedKeysList:
    import capo_bedrock_agentcore_control.types.indexed_key

    out: IndexedKeysList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.indexed_key._deserialize_json(item)
        )
    return out
