"""Generated from Smithy shape ``com.amazonaws.ec2#PublicIpv4Pool``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.public_ipv4_pool_range_set
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class PublicIpv4Pool(TypedDict, closed=True):
    pool_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the address pool.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>A description of the address pool.</p>"""
    pool_address_ranges: NotRequired[
        "capo_ec2.types.public_ipv4_pool_range_set.PublicIpv4PoolRangeSet"
    ]
    """<p>The address ranges.</p>"""
    total_address_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The total number of addresses.</p>"""
    total_available_address_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The total number of available addresses.</p>"""
    network_border_group: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the location from which the address pool is advertised. A network border group is a unique set of Availability Zones or Local Zones from where Amazon Web Services advertises public IP addresses.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Any tags for the address pool.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PublicIpv4Pool:
    out: PublicIpv4Pool = {}  # type: ignore[typeddict-item]
    child_pool_id = el.find("poolId")
    if child_pool_id is not None:
        out["pool_id"] = str(child_pool_id.text or "")
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_pool_address_ranges = el.find("poolAddressRangeSet")
    if child_pool_address_ranges is not None:
        import capo_ec2.types.public_ipv4_pool_range_set

        out["pool_address_ranges"] = (
            capo_ec2.types.public_ipv4_pool_range_set._deserialize_ec2_query(
                child_pool_address_ranges
            )
        )
    child_total_address_count = el.find("totalAddressCount")
    if child_total_address_count is not None:
        out["total_address_count"] = int(child_total_address_count.text or "")
    child_total_available_address_count = el.find("totalAvailableAddressCount")
    if child_total_available_address_count is not None:
        out["total_available_address_count"] = int(
            child_total_available_address_count.text or ""
        )
    child_network_border_group = el.find("networkBorderGroup")
    if child_network_border_group is not None:
        out["network_border_group"] = str(child_network_border_group.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
