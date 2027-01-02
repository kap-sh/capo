"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RerankSourcesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.rerank_source

RerankSourcesList: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.rerank_source.RerankSource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RerankSourcesList) -> list:
    import capo_bedrock_agent_runtime.types.rerank_source

    out: list = []
    for item in value:
        out.append(capo_bedrock_agent_runtime.types.rerank_source._serialize_json(item))
    return out
