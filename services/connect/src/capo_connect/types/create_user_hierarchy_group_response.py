"""Generated from Smithy shape ``com.amazonaws.connect#CreateUserHierarchyGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.hierarchy_group_id


class CreateUserHierarchyGroupResponse(TypedDict, closed=True):
    hierarchy_group_id: NotRequired[
        "capo_connect.types.hierarchy_group_id.HierarchyGroupId"
    ]
    """<p>The identifier of the hierarchy group.</p>"""
    hierarchy_group_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the hierarchy group. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateUserHierarchyGroupResponse:
    out: CreateUserHierarchyGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("HierarchyGroupId") is not None:
        out["hierarchy_group_id"] = data["HierarchyGroupId"]
    if data.get("HierarchyGroupArn") is not None:
        out["hierarchy_group_arn"] = data["HierarchyGroupArn"]
    return out
