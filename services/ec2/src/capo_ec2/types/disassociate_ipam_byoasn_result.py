"""Generated from Smithy shape ``com.amazonaws.ec2#DisassociateIpamByoasnResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.asn_association


class DisassociateIpamByoasnResult(TypedDict, closed=True):
    asn_association: NotRequired["capo_ec2.types.asn_association.AsnAssociation"]
    """<p>An ASN and BYOIP CIDR association.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DisassociateIpamByoasnResult:
    out: DisassociateIpamByoasnResult = {}  # type: ignore[typeddict-item]
    child_asn_association = el.find("asnAssociation")
    if child_asn_association is not None:
        import capo_ec2.types.asn_association

        out["asn_association"] = capo_ec2.types.asn_association._deserialize_ec2_query(
            child_asn_association
        )
    return out
