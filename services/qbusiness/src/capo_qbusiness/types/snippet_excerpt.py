"""Generated from Smithy shape ``com.amazonaws.qbusiness#SnippetExcerpt``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.snippet_excerpt_text


class SnippetExcerpt(TypedDict, closed=True):
    text: NotRequired["capo_qbusiness.types.snippet_excerpt_text.SnippetExcerptText"]
    """<p>The relevant text excerpt from a source that was used to generate a citation text segment in an Amazon Q chat response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SnippetExcerpt:
    out: SnippetExcerpt = {}  # type: ignore[typeddict-item]
    if data.get("text") is not None:
        out["text"] = data["text"]
    return out
