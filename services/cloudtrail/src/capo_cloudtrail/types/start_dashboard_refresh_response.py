"""Generated from Smithy shape ``com.amazonaws.cloudtrail#StartDashboardRefreshResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.refresh_id


class StartDashboardRefreshResponse(TypedDict, closed=True):
    refresh_id: NotRequired["capo_cloudtrail.types.refresh_id.RefreshId"]
    """<p> The refresh ID for the dashboard. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartDashboardRefreshResponse:
    out: StartDashboardRefreshResponse = {}  # type: ignore[typeddict-item]
    if data.get("RefreshId") is not None:
        out["refresh_id"] = data["RefreshId"]
    return out
