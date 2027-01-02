"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#CitationsDelta``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.citation_location
    import capo_bedrock_runtime.types.citation_source_content_list_delta


class CitationsDelta(TypedDict, closed=True):
    title: NotRequired["str"]
    """<p>The title or identifier of the source document being cited.</p>"""
    source: NotRequired["str"]
    """<p>The source from the original search result that provided the cited content.</p>"""
    source_content: NotRequired[
        "capo_bedrock_runtime.types.citation_source_content_list_delta.CitationSourceContentListDelta"
    ]
    """<p>The specific content from the source document that was referenced or cited in the generated response.</p>"""
    location: NotRequired[
        "capo_bedrock_runtime.types.citation_location.CitationLocation"
    ]
    """<p>Specifies the precise location within a source document where cited content can be found. This can include character-level positions, page numbers, or document chunks depending on the document type and indexing method.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CitationsDelta:
    out: CitationsDelta = {}  # type: ignore[typeddict-item]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("source") is not None:
        out["source"] = data["source"]
    if data.get("sourceContent") is not None:
        import capo_bedrock_runtime.types.citation_source_content_list_delta

        out["source_content"] = (
            capo_bedrock_runtime.types.citation_source_content_list_delta._deserialize_json(
                data["sourceContent"]
            )
        )
    if data.get("location") is not None:
        import capo_bedrock_runtime.types.citation_location

        out["location"] = (
            capo_bedrock_runtime.types.citation_location._deserialize_json(
                data["location"]
            )
        )
    return out
