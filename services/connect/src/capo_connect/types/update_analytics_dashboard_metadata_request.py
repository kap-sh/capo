"""Generated from Smithy shape ``com.amazonaws.connect#UpdateAnalyticsDashboardMetadataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_description
    import capo_connect.types.analytics_dashboard_id
    import capo_connect.types.analytics_dashboard_name
    import capo_connect.types.analytics_dashboard_owner_id
    import capo_connect.types.analytics_dashboard_status
    import capo_connect.types.instance_id


class UpdateAnalyticsDashboardMetadataRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    dashboard_id: "capo_connect.types.analytics_dashboard_id.AnalyticsDashboardId"
    """<p>The identifier of the dashboard to update.</p>"""
    name: NotRequired[
        "capo_connect.types.analytics_dashboard_name.AnalyticsDashboardName"
    ]
    """<p>The updated name of the dashboard.</p>"""
    description: NotRequired[
        "capo_connect.types.analytics_dashboard_description.AnalyticsDashboardDescription"
    ]
    """<p>The updated description of the dashboard.</p>"""
    status: NotRequired[
        "capo_connect.types.analytics_dashboard_status.AnalyticsDashboardStatus"
    ]
    """<p>The updated status of the dashboard. Valid values: <code>PUBLISHED</code> | <code>SAVED</code>.</p>"""
    owner_id: NotRequired[
        "capo_connect.types.analytics_dashboard_owner_id.AnalyticsDashboardOwnerId"
    ]
    """<p>The updated identifier of the owner of the dashboard.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAnalyticsDashboardMetadataRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "status" in value:
        import capo_connect.types.analytics_dashboard_status

        out["Status"] = capo_connect.types.analytics_dashboard_status._serialize_json(
            value["status"]
        )
    if "owner_id" in value:
        out["OwnerId"] = value["owner_id"]
    return out
