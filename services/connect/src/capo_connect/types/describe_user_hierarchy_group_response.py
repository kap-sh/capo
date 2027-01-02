"""Generated from Smithy shape ``com.amazonaws.connect#DescribeUserHierarchyGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.hierarchy_group


class DescribeUserHierarchyGroupResponse(TypedDict, closed=True):
    hierarchy_group: NotRequired["capo_connect.types.hierarchy_group.HierarchyGroup"]
    """<p>Information about the hierarchy group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeUserHierarchyGroupResponse:
    out: DescribeUserHierarchyGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("HierarchyGroup") is not None:
        import capo_connect.types.hierarchy_group

        out["hierarchy_group"] = capo_connect.types.hierarchy_group._deserialize_json(
            data["HierarchyGroup"]
        )
    return out
