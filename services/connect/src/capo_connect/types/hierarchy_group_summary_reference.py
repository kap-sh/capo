"""Generated from Smithy shape ``com.amazonaws.connect#HierarchyGroupSummaryReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.hierarchy_group_id


class HierarchyGroupSummaryReference(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.hierarchy_group_id.HierarchyGroupId"]
    """<p>The unique identifier for the hierarchy group.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) for the hierarchy group. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HierarchyGroupSummaryReference:
    out: HierarchyGroupSummaryReference = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
