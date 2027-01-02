"""Generated from Smithy shape ``com.amazonaws.connect#DescribeUserHierarchyStructureResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.hierarchy_structure


class DescribeUserHierarchyStructureResponse(TypedDict, closed=True):
    hierarchy_structure: NotRequired[
        "capo_connect.types.hierarchy_structure.HierarchyStructure"
    ]
    """<p>Information about the hierarchy structure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeUserHierarchyStructureResponse:
    out: DescribeUserHierarchyStructureResponse = {}  # type: ignore[typeddict-item]
    if data.get("HierarchyStructure") is not None:
        import capo_connect.types.hierarchy_structure

        out["hierarchy_structure"] = (
            capo_connect.types.hierarchy_structure._deserialize_json(
                data["HierarchyStructure"]
            )
        )
    return out
