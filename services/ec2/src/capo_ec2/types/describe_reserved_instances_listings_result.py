"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeReservedInstancesListingsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.reserved_instances_listing_list


class DescribeReservedInstancesListingsResult(TypedDict, closed=True):
    reserved_instances_listings: NotRequired[
        "capo_ec2.types.reserved_instances_listing_list.ReservedInstancesListingList"
    ]
    """<p>Information about the Reserved Instance listing.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeReservedInstancesListingsResult:
    out: DescribeReservedInstancesListingsResult = {}  # type: ignore[typeddict-item]
    child_reserved_instances_listings = el.find("reservedInstancesListingsSet")
    if child_reserved_instances_listings is not None:
        import capo_ec2.types.reserved_instances_listing_list

        out["reserved_instances_listings"] = (
            capo_ec2.types.reserved_instances_listing_list._deserialize_ec2_query(
                child_reserved_instances_listings
            )
        )
    return out
