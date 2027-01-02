"""Generated from Smithy shape ``com.amazonaws.qbusiness#TextSegment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.integer
    import capo_qbusiness.types.snippet_excerpt
    import capo_qbusiness.types.source_attribution_media_id
    import capo_qbusiness.types.source_details
    import capo_qbusiness.types.string


class TextSegment(TypedDict, closed=True):
    begin_offset: NotRequired["capo_qbusiness.types.integer.Integer"]
    """<p>The zero-based location in the response string where the source attribution starts.</p>"""
    end_offset: NotRequired["capo_qbusiness.types.integer.Integer"]
    """<p>The zero-based location in the response string where the source attribution ends.</p>"""
    snippet_excerpt: NotRequired["capo_qbusiness.types.snippet_excerpt.SnippetExcerpt"]
    """<p>The relevant text excerpt from a source that was used to generate a citation text segment in an Amazon Q Business chat response.</p>"""
    media_id: NotRequired[
        "capo_qbusiness.types.source_attribution_media_id.SourceAttributionMediaId"
    ]
    """<p>The identifier of the media object associated with the text segment in the source attribution.</p>"""
    media_mime_type: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The MIME type (image/png) of the media object associated with the text segment in the source attribution.</p>"""
    source_details: NotRequired["capo_qbusiness.types.source_details.SourceDetails"]
    """<p>Source information for a segment of extracted text, including its media type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TextSegment:
    out: TextSegment = {}  # type: ignore[typeddict-item]
    if data.get("beginOffset") is not None:
        out["begin_offset"] = data["beginOffset"]
    if data.get("endOffset") is not None:
        out["end_offset"] = data["endOffset"]
    if data.get("snippetExcerpt") is not None:
        import capo_qbusiness.types.snippet_excerpt

        out["snippet_excerpt"] = capo_qbusiness.types.snippet_excerpt._deserialize_json(
            data["snippetExcerpt"]
        )
    if data.get("mediaId") is not None:
        out["media_id"] = data["mediaId"]
    if data.get("mediaMimeType") is not None:
        out["media_mime_type"] = data["mediaMimeType"]
    if data.get("sourceDetails") is not None:
        import capo_qbusiness.types.source_details

        out["source_details"] = capo_qbusiness.types.source_details._deserialize_json(
            data["sourceDetails"]
        )
    return out
