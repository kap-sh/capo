"""Generated from Smithy shape ``com.amazonaws.ec2#GetIpamResourceCidrsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_resource_cidr_set
    import capo_ec2.types.next_token


class GetIpamResourceCidrsResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""
    ipam_resource_cidrs: NotRequired[
        "capo_ec2.types.ipam_resource_cidr_set.IpamResourceCidrSet"
    ]
    """<p>The resource CIDRs.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetIpamResourceCidrsResult:
    out: GetIpamResourceCidrsResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_ipam_resource_cidrs = el.find("ipamResourceCidrSet")
    if child_ipam_resource_cidrs is not None:
        import capo_ec2.types.ipam_resource_cidr_set

        out["ipam_resource_cidrs"] = (
            capo_ec2.types.ipam_resource_cidr_set._deserialize_ec2_query(
                child_ipam_resource_cidrs
            )
        )
    return out
