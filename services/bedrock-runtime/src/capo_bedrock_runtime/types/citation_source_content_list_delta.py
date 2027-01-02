"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#CitationSourceContentListDelta``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.citation_source_content_delta

CitationSourceContentListDelta: TypeAlias = list[
    "capo_bedrock_runtime.types.citation_source_content_delta.CitationSourceContentDelta"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CitationSourceContentListDelta:
    import capo_bedrock_runtime.types.citation_source_content_delta

    out: CitationSourceContentListDelta = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_runtime.types.citation_source_content_delta._deserialize_json(
                item
            )
        )
    return out
