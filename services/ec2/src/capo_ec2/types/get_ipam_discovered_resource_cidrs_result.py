"""Generated from Smithy shape ``com.amazonaws.ec2#GetIpamDiscoveredResourceCidrsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_discovered_resource_cidr_set
    import capo_ec2.types.next_token


class GetIpamDiscoveredResourceCidrsResult(TypedDict, closed=True):
    ipam_discovered_resource_cidrs: NotRequired[
        "capo_ec2.types.ipam_discovered_resource_cidr_set.IpamDiscoveredResourceCidrSet"
    ]
    """<p>Discovered resource CIDRs.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>Specify the pagination token from a previous request to retrieve the next page of results.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetIpamDiscoveredResourceCidrsResult:
    out: GetIpamDiscoveredResourceCidrsResult = {}  # type: ignore[typeddict-item]
    child_ipam_discovered_resource_cidrs = el.find("ipamDiscoveredResourceCidrSet")
    if child_ipam_discovered_resource_cidrs is not None:
        import capo_ec2.types.ipam_discovered_resource_cidr_set

        out["ipam_discovered_resource_cidrs"] = (
            capo_ec2.types.ipam_discovered_resource_cidr_set._deserialize_ec2_query(
                child_ipam_discovered_resource_cidrs
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
