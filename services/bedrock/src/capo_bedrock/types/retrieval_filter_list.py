"""Generated from Smithy shape ``com.amazonaws.bedrock#RetrievalFilterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.retrieval_filter

RetrievalFilterList: TypeAlias = list[
    "capo_bedrock.types.retrieval_filter.RetrievalFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RetrievalFilterList) -> list:
    import capo_bedrock.types.retrieval_filter

    out: list = []
    for item in value:
        out.append(capo_bedrock.types.retrieval_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RetrievalFilterList:
    import capo_bedrock.types.retrieval_filter

    out: RetrievalFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.retrieval_filter._deserialize_json(item))
    return out


def _redact_sensitive(value: RetrievalFilterList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
