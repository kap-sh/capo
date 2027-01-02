"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeRegionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.region_list


class DescribeRegionsResult(TypedDict, closed=True):
    regions: NotRequired["capo_ec2.types.region_list.RegionList"]
    """<p>Information about the Regions.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeRegionsResult:
    out: DescribeRegionsResult = {}  # type: ignore[typeddict-item]
    child_regions = el.find("regionInfo")
    if child_regions is not None:
        import capo_ec2.types.region_list

        out["regions"] = capo_ec2.types.region_list._deserialize_ec2_query(
            child_regions
        )
    return out
