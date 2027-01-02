"""Generated from Smithy shape ``com.amazonaws.qconnect#GetContentSummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.content_summary


class GetContentSummaryResponse(TypedDict, closed=True):
    content_summary: NotRequired["capo_qconnect.types.content_summary.ContentSummary"]
    """<p>The content summary.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetContentSummaryResponse:
    out: GetContentSummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("contentSummary") is not None:
        import capo_qconnect.types.content_summary

        out["content_summary"] = capo_qconnect.types.content_summary._deserialize_json(
            data["contentSummary"]
        )
    return out
