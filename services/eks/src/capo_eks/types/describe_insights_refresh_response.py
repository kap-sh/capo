"""Generated from Smithy shape ``com.amazonaws.eks#DescribeInsightsRefreshResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.insights_refresh_status
    import capo_eks.types.string
    import capo_eks.types.timestamp


class DescribeInsightsRefreshResponse(TypedDict, closed=True):
    message: NotRequired["capo_eks.types.string.String"]
    """<p>The message associated with the insights refresh operation.</p>"""
    status: NotRequired["capo_eks.types.insights_refresh_status.InsightsRefreshStatus"]
    """<p>The current status of the insights refresh operation.</p>"""
    started_at: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The date and time when the insights refresh operation started.</p>"""
    ended_at: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The date and time when the insights refresh operation ended.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeInsightsRefreshResponse:
    out: DescribeInsightsRefreshResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("status") is not None:
        import capo_eks.types.insights_refresh_status

        out["status"] = capo_eks.types.insights_refresh_status._deserialize_json(
            data["status"]
        )
    if data.get("startedAt") is not None:
        import capo_eks.types.timestamp

        out["started_at"] = capo_eks.types.timestamp._deserialize_json(
            data["startedAt"]
        )
    if data.get("endedAt") is not None:
        import capo_eks.types.timestamp

        out["ended_at"] = capo_eks.types.timestamp._deserialize_json(data["endedAt"])
    return out
