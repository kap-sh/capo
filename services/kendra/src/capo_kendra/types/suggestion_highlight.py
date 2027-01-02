"""Generated from Smithy shape ``com.amazonaws.kendra#SuggestionHighlight``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.integer


class SuggestionHighlight(TypedDict, closed=True):
    begin_offset: NotRequired["capo_kendra.types.integer.Integer"]
    """<p>The zero-based location in the response string where the highlight starts.</p>"""
    end_offset: NotRequired["capo_kendra.types.integer.Integer"]
    """<p>The zero-based location in the response string where the highlight ends.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SuggestionHighlight:
    out: SuggestionHighlight = {}  # type: ignore[typeddict-item]
    if data.get("BeginOffset") is not None:
        out["begin_offset"] = data["BeginOffset"]
    if data.get("EndOffset") is not None:
        out["end_offset"] = data["EndOffset"]
    return out
