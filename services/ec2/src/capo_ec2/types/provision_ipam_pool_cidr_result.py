"""Generated from Smithy shape ``com.amazonaws.ec2#ProvisionIpamPoolCidrResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_pool_cidr


class ProvisionIpamPoolCidrResult(TypedDict, closed=True):
    ipam_pool_cidr: NotRequired["capo_ec2.types.ipam_pool_cidr.IpamPoolCidr"]
    """<p>Information about the provisioned CIDR.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ProvisionIpamPoolCidrResult:
    out: ProvisionIpamPoolCidrResult = {}  # type: ignore[typeddict-item]
    child_ipam_pool_cidr = el.find("ipamPoolCidr")
    if child_ipam_pool_cidr is not None:
        import capo_ec2.types.ipam_pool_cidr

        out["ipam_pool_cidr"] = capo_ec2.types.ipam_pool_cidr._deserialize_ec2_query(
            child_ipam_pool_cidr
        )
    return out
