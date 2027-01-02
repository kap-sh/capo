"""Generated from Smithy shape ``com.amazonaws.ec2#DescribePlacementGroupsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.placement_group_list


class DescribePlacementGroupsResult(TypedDict, closed=True):
    placement_groups: NotRequired[
        "capo_ec2.types.placement_group_list.PlacementGroupList"
    ]
    """<p>Information about the placement groups.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribePlacementGroupsResult:
    out: DescribePlacementGroupsResult = {}  # type: ignore[typeddict-item]
    child_placement_groups = el.find("placementGroupSet")
    if child_placement_groups is not None:
        import capo_ec2.types.placement_group_list

        out["placement_groups"] = (
            capo_ec2.types.placement_group_list._deserialize_ec2_query(
                child_placement_groups
            )
        )
    return out
