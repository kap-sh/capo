"""Generated from Smithy shape ``com.amazonaws.quicksight#ListCustomPermissionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.custom_permissions_list
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class ListCustomPermissionsResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    custom_permissions_list: NotRequired[
        "capo_quicksight.types.custom_permissions_list.CustomPermissionsList"
    ]
    """<p>A list of custom permissions profiles.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCustomPermissionsResponse:
    out: ListCustomPermissionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CustomPermissionsList") is not None:
        import capo_quicksight.types.custom_permissions_list

        out["custom_permissions_list"] = (
            capo_quicksight.types.custom_permissions_list._deserialize_json(
                data["CustomPermissionsList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
