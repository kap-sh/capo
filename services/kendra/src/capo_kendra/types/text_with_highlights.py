"""Generated from Smithy shape ``com.amazonaws.kendra#TextWithHighlights``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.highlight_list
    import capo_kendra.types.string


class TextWithHighlights(TypedDict, closed=True):
    text: NotRequired["capo_kendra.types.string.String"]
    """<p>The text to display to the user.</p>"""
    highlights: NotRequired["capo_kendra.types.highlight_list.HighlightList"]
    """<p>The beginning and end of the text that should be highlighted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TextWithHighlights:
    out: TextWithHighlights = {}  # type: ignore[typeddict-item]
    if data.get("Text") is not None:
        out["text"] = data["Text"]
    if data.get("Highlights") is not None:
        import capo_kendra.types.highlight_list

        out["highlights"] = capo_kendra.types.highlight_list._deserialize_aws_json_1_1(
            data["Highlights"]
        )
    return out
