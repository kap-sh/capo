"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyIpamPoolResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_pool


class ModifyIpamPoolResult(TypedDict, closed=True):
    ipam_pool: NotRequired["capo_ec2.types.ipam_pool.IpamPool"]
    """<p>The results of the modification.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ModifyIpamPoolResult:
    out: ModifyIpamPoolResult = {}  # type: ignore[typeddict-item]
    child_ipam_pool = el.find("ipamPool")
    if child_ipam_pool is not None:
        import capo_ec2.types.ipam_pool

        out["ipam_pool"] = capo_ec2.types.ipam_pool._deserialize_ec2_query(
            child_ipam_pool
        )
    return out
