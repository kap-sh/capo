"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#CitationSourceContentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.citation_source_content

CitationSourceContentList: TypeAlias = list[
    "capo_bedrock_runtime.types.citation_source_content.CitationSourceContent"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CitationSourceContentList) -> list:
    import capo_bedrock_runtime.types.citation_source_content

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_runtime.types.citation_source_content._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> CitationSourceContentList:
    import capo_bedrock_runtime.types.citation_source_content

    out: CitationSourceContentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_runtime.types.citation_source_content._deserialize_json(item)
        )
    return out
