"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#Citation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.citation_location
    import capo_bedrock_runtime.types.citation_source_content_list


class Citation(TypedDict, closed=True):
    title: NotRequired["str"]
    """<p>The title or identifier of the source document being cited.</p>"""
    source: NotRequired["str"]
    """<p>The source from the original search result that provided the cited content.</p>"""
    source_content: NotRequired[
        "capo_bedrock_runtime.types.citation_source_content_list.CitationSourceContentList"
    ]
    """<p>The specific content from the source document that was referenced or cited in the generated response.</p>"""
    location: NotRequired[
        "capo_bedrock_runtime.types.citation_location.CitationLocation"
    ]
    """<p>The precise location within the source document where the cited content can be found, including character positions, page numbers, or chunk identifiers.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Citation) -> dict:
    out: dict = {}
    if "title" in value:
        out["title"] = value["title"]
    if "source" in value:
        out["source"] = value["source"]
    if "source_content" in value:
        import capo_bedrock_runtime.types.citation_source_content_list

        out["sourceContent"] = (
            capo_bedrock_runtime.types.citation_source_content_list._serialize_json(
                value["source_content"]
            )
        )
    if "location" in value:
        import capo_bedrock_runtime.types.citation_location

        out["location"] = capo_bedrock_runtime.types.citation_location._serialize_json(
            value["location"]
        )
    return out


def _deserialize_json(data: dict) -> Citation:
    out: Citation = {}  # type: ignore[typeddict-item]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("source") is not None:
        out["source"] = data["source"]
    if data.get("sourceContent") is not None:
        import capo_bedrock_runtime.types.citation_source_content_list

        out["source_content"] = (
            capo_bedrock_runtime.types.citation_source_content_list._deserialize_json(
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
