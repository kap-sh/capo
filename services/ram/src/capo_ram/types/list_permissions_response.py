"""Generated from Smithy shape ``com.amazonaws.ram#ListPermissionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ram.types.resource_share_permission_list
    import capo_ram.types.string


class ListPermissionsResponse(TypedDict, closed=True):
    permissions: NotRequired[
        "capo_ram.types.resource_share_permission_list.ResourceSharePermissionList"
    ]
    """<p>An array of objects with information about the permissions.</p>"""
    next_token: NotRequired["capo_ram.types.string.String"]
    """<p>If present, this value indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>. This indicates that this is the last page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPermissionsResponse:
    out: ListPermissionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("permissions") is not None:
        import capo_ram.types.resource_share_permission_list

        out["permissions"] = (
            capo_ram.types.resource_share_permission_list._deserialize_json(
                data["permissions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
