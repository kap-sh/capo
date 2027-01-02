"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RetrievedReferences``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.retrieved_reference

RetrievedReferences: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.retrieved_reference.RetrievedReference"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RetrievedReferences:
    import capo_bedrock_agent_runtime.types.retrieved_reference

    out: RetrievedReferences = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent_runtime.types.retrieved_reference._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RetrievedReferences) -> list[Any]:
    import capo_bedrock_agent_runtime.types.retrieved_reference

    return [
        capo_bedrock_agent_runtime.types.retrieved_reference._redact_sensitive(item)
        for item in value
    ]
