"""Generated from Smithy shape ``com.amazonaws.connect#HierarchyGroupSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.hierarchy_group_id
    import capo_connect.types.hierarchy_group_name
    import capo_connect.types.region_name
    import capo_connect.types.timestamp


class HierarchyGroupSummary(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.hierarchy_group_id.HierarchyGroupId"]
    """<p>The identifier of the hierarchy group.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the hierarchy group.</p>"""
    name: NotRequired["capo_connect.types.hierarchy_group_name.HierarchyGroupName"]
    """<p>The name of the hierarchy group.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when this resource was last modified.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Amazon Web Services Region where this resource was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HierarchyGroupSummary:
    out: HierarchyGroupSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    return out
