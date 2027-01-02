"""Generated from Smithy shape ``com.amazonaws.connect#DescribeAnalyticsDashboardRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_id
    import capo_connect.types.instance_id


class DescribeAnalyticsDashboardRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    dashboard_id: "capo_connect.types.analytics_dashboard_id.AnalyticsDashboardId"
    """<p>The identifier of the dashboard.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeAnalyticsDashboardRequest) -> dict:
    out: dict = {}
    return out
