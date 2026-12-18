"""Generated from Smithy shape ``com.amazonaws.finspacedata#ListUsersByPermissionGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.pagination_token
    import capo_finspace_data.types.permission_group_id
    import capo_finspace_data.types.result_limit


class ListUsersByPermissionGroupRequest(TypedDict, closed=True):
    permission_group_id: (
        "capo_finspace_data.types.permission_group_id.PermissionGroupId"
    )
    """<p>The unique identifier for the permission group.</p>"""
    next_token: NotRequired["capo_finspace_data.types.pagination_token.PaginationToken"]
    """<p>A token that indicates where a results page should begin.</p>"""
    max_results: "capo_finspace_data.types.result_limit.ResultLimit"
    """<p>The maximum number of results per page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListUsersByPermissionGroupRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListUsersByPermissionGroupRequest:
    out: ListUsersByPermissionGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("permissionGroupId") is not None:
        out["permission_group_id"] = data["permissionGroupId"]
    else:
        out["permission_group_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    else:
        out["max_results"] = 0
    return out
