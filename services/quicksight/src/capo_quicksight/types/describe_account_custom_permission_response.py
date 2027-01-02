"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeAccountCustomPermissionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.custom_permissions_name
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DescribeAccountCustomPermissionResponse(TypedDict, closed=True):
    custom_permissions_name: NotRequired[
        "capo_quicksight.types.custom_permissions_name.CustomPermissionsName"
    ]
    """<p>The name of the custom permissions profile.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAccountCustomPermissionResponse:
    out: DescribeAccountCustomPermissionResponse = {}  # type: ignore[typeddict-item]
    if data.get("CustomPermissionsName") is not None:
        out["custom_permissions_name"] = data["CustomPermissionsName"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    else:
        out["status"] = 0
    return out
