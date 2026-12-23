"""Generated from Smithy shape ``com.amazonaws.connect#DeleteAnalyticsDashboardRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_id
    import capo_connect.types.instance_id


class DeleteAnalyticsDashboardRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    dashboard_id: "capo_connect.types.analytics_dashboard_id.AnalyticsDashboardId"
    """<p>The identifier of the dashboard to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAnalyticsDashboardRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteAnalyticsDashboardRequest:
    out: DeleteAnalyticsDashboardRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("DashboardId") is not None:
        out["dashboard_id"] = data["DashboardId"]
    else:
        out["dashboard_id"] = ""
    return out
