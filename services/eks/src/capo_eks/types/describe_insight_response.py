"""Generated from Smithy shape ``com.amazonaws.eks#DescribeInsightResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.insight


class DescribeInsightResponse(TypedDict, closed=True):
    insight: NotRequired["capo_eks.types.insight.Insight"]
    """<p>The full description of the insight.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeInsightResponse:
    out: DescribeInsightResponse = {}  # type: ignore[typeddict-item]
    if data.get("insight") is not None:
        import capo_eks.types.insight

        out["insight"] = capo_eks.types.insight._deserialize_json(data["insight"])
    return out
