"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateDashboardPermissionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.link_sharing_configuration
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.update_resource_permission_list


class UpdateDashboardPermissionsResponse(TypedDict, closed=True):
    dashboard_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dashboard.</p>"""
    dashboard_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID for the dashboard.</p>"""
    permissions: NotRequired[
        "capo_quicksight.types.update_resource_permission_list.UpdateResourcePermissionList"
    ]
    """<p>Information about the permissions on the dashboard.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    link_sharing_configuration: NotRequired[
        "capo_quicksight.types.link_sharing_configuration.LinkSharingConfiguration"
    ]
    """<p>Updates the permissions of a shared link to an Quick Sight dashboard.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDashboardPermissionsResponse:
    out: UpdateDashboardPermissionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DashboardArn") is not None:
        out["dashboard_arn"] = data["DashboardArn"]
    if data.get("DashboardId") is not None:
        out["dashboard_id"] = data["DashboardId"]
    if data.get("Permissions") is not None:
        import capo_quicksight.types.update_resource_permission_list

        out["permissions"] = (
            capo_quicksight.types.update_resource_permission_list._deserialize_json(
                data["Permissions"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("LinkSharingConfiguration") is not None:
        import capo_quicksight.types.link_sharing_configuration

        out["link_sharing_configuration"] = (
            capo_quicksight.types.link_sharing_configuration._deserialize_json(
                data["LinkSharingConfiguration"]
            )
        )
    return out
