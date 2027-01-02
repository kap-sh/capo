"""Generated from Smithy shape ``com.amazonaws.ec2#DeprovisionIpamByoasnResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.byoasn


class DeprovisionIpamByoasnResult(TypedDict, closed=True):
    byoasn: NotRequired["capo_ec2.types.byoasn.Byoasn"]
    """<p>An ASN and BYOIP CIDR association.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeprovisionIpamByoasnResult:
    out: DeprovisionIpamByoasnResult = {}  # type: ignore[typeddict-item]
    child_byoasn = el.find("byoasn")
    if child_byoasn is not None:
        import capo_ec2.types.byoasn

        out["byoasn"] = capo_ec2.types.byoasn._deserialize_ec2_query(child_byoasn)
    return out
