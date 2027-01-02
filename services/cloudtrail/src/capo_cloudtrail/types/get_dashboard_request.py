"""Generated from Smithy shape ``com.amazonaws.cloudtrail#GetDashboardRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.dashboard_arn


class GetDashboardRequest(TypedDict, closed=True):
    dashboard_id: "capo_cloudtrail.types.dashboard_arn.DashboardArn"
    """<p> The name or ARN for the dashboard. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetDashboardRequest) -> dict:
    out: dict = {}
    out["DashboardId"] = value["dashboard_id"]
    return out
