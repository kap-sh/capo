"""Generated from Smithy shape ``com.amazonaws.bedrock#RagConfigs``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.rag_config

RagConfigs: TypeAlias = list["capo_bedrock.types.rag_config.RAGConfig"]


# --- restJson1 ser/de ---
def _serialize_json(value: RagConfigs) -> list:
    import capo_bedrock.types.rag_config

    out: list = []
    for item in value:
        out.append(capo_bedrock.types.rag_config._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RagConfigs:
    import capo_bedrock.types.rag_config

    out: RagConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.rag_config._deserialize_json(item))
    return out


def _redact_sensitive(value: RagConfigs) -> list[Any]:
    import capo_bedrock.types.rag_config

    return [capo_bedrock.types.rag_config._redact_sensitive(item) for item in value]
