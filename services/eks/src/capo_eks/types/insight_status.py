"""Generated from Smithy shape ``com.amazonaws.eks#InsightStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.insight_status_value
    import capo_eks.types.string


class InsightStatus(TypedDict, closed=True):
    status: NotRequired["capo_eks.types.insight_status_value.InsightStatusValue"]
    """<p>The status of the resource.</p>"""
    reason: NotRequired["capo_eks.types.string.String"]
    """<p>Explanation on the reasoning for the status of the resource. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InsightStatus:
    out: InsightStatus = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_eks.types.insight_status_value

        out["status"] = capo_eks.types.insight_status_value._deserialize_json(
            data["status"]
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out
