"""Generated from Smithy shape ``com.amazonaws.eks#StartInsightsRefreshResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.insights_refresh_status
    import capo_eks.types.string


class StartInsightsRefreshResponse(TypedDict, closed=True):
    message: NotRequired["capo_eks.types.string.String"]
    """<p>The message associated with the insights refresh operation.</p>"""
    status: NotRequired["capo_eks.types.insights_refresh_status.InsightsRefreshStatus"]
    """<p>The current status of the insights refresh operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartInsightsRefreshResponse:
    out: StartInsightsRefreshResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("status") is not None:
        import capo_eks.types.insights_refresh_status

        out["status"] = capo_eks.types.insights_refresh_status._deserialize_json(
            data["status"]
        )
    return out
