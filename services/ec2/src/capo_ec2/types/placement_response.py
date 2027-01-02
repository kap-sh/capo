"""Generated from Smithy shape ``com.amazonaws.ec2#PlacementResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.placement_group_name


class PlacementResponse(TypedDict, closed=True):
    group_name: NotRequired["capo_ec2.types.placement_group_name.PlacementGroupName"]
    """<p>The name of the placement group that the instance is in.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PlacementResponse:
    out: PlacementResponse = {}  # type: ignore[typeddict-item]
    child_group_name = el.find("groupName")
    if child_group_name is not None:
        out["group_name"] = str(child_group_name.text or "")
    return out
