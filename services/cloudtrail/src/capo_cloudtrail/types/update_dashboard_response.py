"""Generated from Smithy shape ``com.amazonaws.cloudtrail#UpdateDashboardResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.dashboard_arn
    import capo_cloudtrail.types.dashboard_name
    import capo_cloudtrail.types.dashboard_type
    import capo_cloudtrail.types.date
    import capo_cloudtrail.types.refresh_schedule
    import capo_cloudtrail.types.termination_protection_enabled
    import capo_cloudtrail.types.widget_list


class UpdateDashboardResponse(TypedDict, closed=True):
    dashboard_arn: NotRequired["capo_cloudtrail.types.dashboard_arn.DashboardArn"]
    """<p> The ARN for the dashboard. </p>"""
    name: NotRequired["capo_cloudtrail.types.dashboard_name.DashboardName"]
    """<p> The name for the dashboard. </p>"""
    type: NotRequired["capo_cloudtrail.types.dashboard_type.DashboardType"]
    """<p> The type of dashboard. </p>"""
    widgets: NotRequired["capo_cloudtrail.types.widget_list.WidgetList"]
    """<p> An array of widgets for the dashboard. </p>"""
    refresh_schedule: NotRequired[
        "capo_cloudtrail.types.refresh_schedule.RefreshSchedule"
    ]
    """<p> The refresh schedule for the dashboard, if configured. </p>"""
    termination_protection_enabled: NotRequired[
        "capo_cloudtrail.types.termination_protection_enabled.TerminationProtectionEnabled"
    ]
    """<p> Indicates whether termination protection is enabled for the dashboard. </p>"""
    created_timestamp: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p> The timestamp that shows when the dashboard was created. </p>"""
    updated_timestamp: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p> The timestamp that shows when the dashboard was updated. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateDashboardResponse:
    out: UpdateDashboardResponse = {}  # type: ignore[typeddict-item]
    if data.get("DashboardArn") is not None:
        out["dashboard_arn"] = data["DashboardArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        import capo_cloudtrail.types.dashboard_type

        out["type"] = capo_cloudtrail.types.dashboard_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("Widgets") is not None:
        import capo_cloudtrail.types.widget_list

        out["widgets"] = capo_cloudtrail.types.widget_list._deserialize_aws_json_1_1(
            data["Widgets"]
        )
    if data.get("RefreshSchedule") is not None:
        import capo_cloudtrail.types.refresh_schedule

        out["refresh_schedule"] = (
            capo_cloudtrail.types.refresh_schedule._deserialize_aws_json_1_1(
                data["RefreshSchedule"]
            )
        )
    if data.get("TerminationProtectionEnabled") is not None:
        out["termination_protection_enabled"] = data["TerminationProtectionEnabled"]
    if data.get("CreatedTimestamp") is not None:
        import capo_cloudtrail.types.date

        out["created_timestamp"] = capo_cloudtrail.types.date._deserialize_aws_json_1_1(
            data["CreatedTimestamp"]
        )
    if data.get("UpdatedTimestamp") is not None:
        import capo_cloudtrail.types.date

        out["updated_timestamp"] = capo_cloudtrail.types.date._deserialize_aws_json_1_1(
            data["UpdatedTimestamp"]
        )
    return out
