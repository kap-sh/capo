"""Generated from Smithy shape ``com.amazonaws.connect#CreateAnalyticsDashboardResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_id
    import capo_connect.types.arn


class CreateAnalyticsDashboardResponse(TypedDict, closed=True):
    dashboard_arn: "capo_connect.types.arn.ARN"
    """<p>The Amazon Resource Name (ARN) of the dashboard.</p>"""
    dashboard_id: "capo_connect.types.analytics_dashboard_id.AnalyticsDashboardId"
    """<p>The identifier of the dashboard.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateAnalyticsDashboardResponse) -> dict:
    out: dict = {}
    out["DashboardArn"] = value["dashboard_arn"]
    out["DashboardId"] = value["dashboard_id"]
    return out


def deserialize_json(data: dict) -> CreateAnalyticsDashboardResponse:
    out: CreateAnalyticsDashboardResponse = {}  # type: ignore[typeddict-item]
    if data.get("DashboardArn") is not None:
        out["dashboard_arn"] = data["DashboardArn"]
    else:
        out["dashboard_arn"] = ""
    if data.get("DashboardId") is not None:
        out["dashboard_id"] = data["DashboardId"]
    else:
        out["dashboard_id"] = ""
    return out
