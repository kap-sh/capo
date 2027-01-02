"""Generated from Smithy shape ``com.amazonaws.xray#GetInsightResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.insight


class GetInsightResult(TypedDict, closed=True):
    insight: NotRequired["capo_xray.types.insight.Insight"]
    """<p>The summary information of an insight.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInsightResult:
    out: GetInsightResult = {}  # type: ignore[typeddict-item]
    if data.get("Insight") is not None:
        import capo_xray.types.insight

        out["insight"] = capo_xray.types.insight._deserialize_json(data["Insight"])
    return out
