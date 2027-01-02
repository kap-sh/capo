"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateDashboardResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.resource_status
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class UpdateDashboardResponse(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    version_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The ARN of the dashboard, including the version number.</p>"""
    dashboard_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID for the dashboard.</p>"""
    creation_status: NotRequired["capo_quicksight.types.resource_status.ResourceStatus"]
    """<p>The creation status of the request.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDashboardResponse:
    out: UpdateDashboardResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("VersionArn") is not None:
        out["version_arn"] = data["VersionArn"]
    if data.get("DashboardId") is not None:
        out["dashboard_id"] = data["DashboardId"]
    if data.get("CreationStatus") is not None:
        import capo_quicksight.types.resource_status

        out["creation_status"] = (
            capo_quicksight.types.resource_status._deserialize_json(
                data["CreationStatus"]
            )
        )
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    else:
        out["status"] = 0
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
