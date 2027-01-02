"""Generated from Smithy shape ``com.amazonaws.ec2#Ipv4PrefixSpecificationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class Ipv4PrefixSpecificationResponse(TypedDict, closed=True):
    ipv4_prefix: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 delegated prefixes assigned to the network interface.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> Ipv4PrefixSpecificationResponse:
    out: Ipv4PrefixSpecificationResponse = {}  # type: ignore[typeddict-item]
    child_ipv4_prefix = el.find("ipv4Prefix")
    if child_ipv4_prefix is not None:
        out["ipv4_prefix"] = str(child_ipv4_prefix.text or "")
    return out
