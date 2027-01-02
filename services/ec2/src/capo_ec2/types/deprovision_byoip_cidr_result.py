"""Generated from Smithy shape ``com.amazonaws.ec2#DeprovisionByoipCidrResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.byoip_cidr


class DeprovisionByoipCidrResult(TypedDict, closed=True):
    byoip_cidr: NotRequired["capo_ec2.types.byoip_cidr.ByoipCidr"]
    """<p>Information about the address range.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeprovisionByoipCidrResult:
    out: DeprovisionByoipCidrResult = {}  # type: ignore[typeddict-item]
    child_byoip_cidr = el.find("byoipCidr")
    if child_byoip_cidr is not None:
        import capo_ec2.types.byoip_cidr

        out["byoip_cidr"] = capo_ec2.types.byoip_cidr._deserialize_ec2_query(
            child_byoip_cidr
        )
    return out
