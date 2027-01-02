"""Generated from Smithy shape ``com.amazonaws.ec2#GetIpamDiscoveredPublicAddressesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_discovered_public_address_set
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.next_token


class GetIpamDiscoveredPublicAddressesResult(TypedDict, closed=True):
    ipam_discovered_public_addresses: NotRequired[
        "capo_ec2.types.ipam_discovered_public_address_set.IpamDiscoveredPublicAddressSet"
    ]
    """<p>IPAM discovered public addresses.</p>"""
    oldest_sample_time: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The oldest successful resource discovery time.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetIpamDiscoveredPublicAddressesResult:
    out: GetIpamDiscoveredPublicAddressesResult = {}  # type: ignore[typeddict-item]
    child_ipam_discovered_public_addresses = el.find("ipamDiscoveredPublicAddressSet")
    if child_ipam_discovered_public_addresses is not None:
        import capo_ec2.types.ipam_discovered_public_address_set

        out["ipam_discovered_public_addresses"] = (
            capo_ec2.types.ipam_discovered_public_address_set._deserialize_ec2_query(
                child_ipam_discovered_public_addresses
            )
        )
    child_oldest_sample_time = el.find("oldestSampleTime")
    if child_oldest_sample_time is not None:
        import capo_ec2.types.millisecond_date_time

        out["oldest_sample_time"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_oldest_sample_time
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
