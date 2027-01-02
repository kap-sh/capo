"""Generated from Smithy shape ``com.amazonaws.ec2#GetIpamPoolCidrsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_pool_cidr_set
    import capo_ec2.types.next_token


class GetIpamPoolCidrsResult(TypedDict, closed=True):
    ipam_pool_cidrs: NotRequired["capo_ec2.types.ipam_pool_cidr_set.IpamPoolCidrSet"]
    """<p>Information about the CIDRs provisioned to an IPAM pool.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetIpamPoolCidrsResult:
    out: GetIpamPoolCidrsResult = {}  # type: ignore[typeddict-item]
    child_ipam_pool_cidrs = el.find("ipamPoolCidrSet")
    if child_ipam_pool_cidrs is not None:
        import capo_ec2.types.ipam_pool_cidr_set

        out["ipam_pool_cidrs"] = (
            capo_ec2.types.ipam_pool_cidr_set._deserialize_ec2_query(
                child_ipam_pool_cidrs
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
