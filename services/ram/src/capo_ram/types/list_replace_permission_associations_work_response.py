"""Generated from Smithy shape ``com.amazonaws.ram#ListReplacePermissionAssociationsWorkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ram.types.replace_permission_associations_work_list
    import capo_ram.types.string


class ListReplacePermissionAssociationsWorkResponse(TypedDict, closed=True):
    replace_permission_associations_works: NotRequired[
        "capo_ram.types.replace_permission_associations_work_list.ReplacePermissionAssociationsWorkList"
    ]
    """<p>An array of data structures that provide details of the matching work IDs.</p>"""
    next_token: NotRequired["capo_ram.types.string.String"]
    """<p>If present, this value indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>. This indicates that this is the last page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListReplacePermissionAssociationsWorkResponse:
    out: ListReplacePermissionAssociationsWorkResponse = {}  # type: ignore[typeddict-item]
    if data.get("replacePermissionAssociationsWorks") is not None:
        import capo_ram.types.replace_permission_associations_work_list

        out["replace_permission_associations_works"] = (
            capo_ram.types.replace_permission_associations_work_list._deserialize_json(
                data["replacePermissionAssociationsWorks"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
