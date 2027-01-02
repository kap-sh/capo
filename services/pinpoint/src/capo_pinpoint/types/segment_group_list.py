"""Generated from Smithy shape ``com.amazonaws.pinpoint#SegmentGroupList``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.include
    import capo_pinpoint.types.list_of_segment_group


class SegmentGroupList(TypedDict, closed=True):
    groups: NotRequired["capo_pinpoint.types.list_of_segment_group.ListOfSegmentGroup"]
    """<p>An array that defines the set of segment criteria to evaluate when handling segment groups for the segment.</p>"""
    include: NotRequired["capo_pinpoint.types.include.Include"]
    """<p>Specifies how to handle multiple segment groups for the segment. For example, if the segment includes three segment groups, whether the resulting segment includes endpoints that match all, any, or none of the segment groups.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SegmentGroupList) -> dict:
    out: dict = {}
    if "groups" in value:
        import capo_pinpoint.types.list_of_segment_group

        out["Groups"] = capo_pinpoint.types.list_of_segment_group._serialize_json(
            value["groups"]
        )
    if "include" in value:
        import capo_pinpoint.types.include

        out["Include"] = capo_pinpoint.types.include._serialize_json(value["include"])
    return out


def _deserialize_json(data: dict) -> SegmentGroupList:
    out: SegmentGroupList = {}  # type: ignore[typeddict-item]
    if data.get("Groups") is not None:
        import capo_pinpoint.types.list_of_segment_group

        out["groups"] = capo_pinpoint.types.list_of_segment_group._deserialize_json(
            data["Groups"]
        )
    if data.get("Include") is not None:
        import capo_pinpoint.types.include

        out["include"] = capo_pinpoint.types.include._deserialize_json(data["Include"])
    return out
