"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateAppPermissionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.app_id
    import capo_quicksight.types.app_visibility
    import capo_quicksight.types.resource_permission_list


class UpdateAppPermissionsResponse(TypedDict, closed=True):
    arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the app.</p>"""
    app_id: NotRequired["capo_quicksight.types.app_id.AppId"]
    """<p>The ID of the app.</p>"""
    permissions: NotRequired[
        "capo_quicksight.types.resource_permission_list.ResourcePermissionList"
    ]
    """<p>The updated resource permissions for the app.</p>"""
    visibility: NotRequired["capo_quicksight.types.app_visibility.AppVisibility"]
    """<p>The visibility of the app after the update (<code>PRIVATE</code> or <code>PUBLIC</code>).</p>"""
    request_id: NotRequired["str"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAppPermissionsResponse:
    out: UpdateAppPermissionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("AppId") is not None:
        out["app_id"] = data["AppId"]
    if data.get("Permissions") is not None:
        import capo_quicksight.types.resource_permission_list

        out["permissions"] = (
            capo_quicksight.types.resource_permission_list._deserialize_json(
                data["Permissions"]
            )
        )
    if data.get("Visibility") is not None:
        import capo_quicksight.types.app_visibility

        out["visibility"] = capo_quicksight.types.app_visibility._deserialize_json(
            data["Visibility"]
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
