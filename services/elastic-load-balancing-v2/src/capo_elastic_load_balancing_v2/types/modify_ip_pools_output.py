"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ModifyIpPoolsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.ipam_pools


class ModifyIpPoolsOutput(TypedDict, closed=True):
    ipam_pools: NotRequired["capo_elastic_load_balancing_v2.types.ipam_pools.IpamPools"]
    """<p>The IPAM pool ID.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ModifyIpPoolsOutput:
    out: ModifyIpPoolsOutput = {}  # type: ignore[typeddict-item]
    child_ipam_pools = el.find("IpamPools")
    if child_ipam_pools is not None:
        import capo_elastic_load_balancing_v2.types.ipam_pools

        out["ipam_pools"] = (
            capo_elastic_load_balancing_v2.types.ipam_pools._deserialize_query(
                child_ipam_pools
            )
        )
    return out
