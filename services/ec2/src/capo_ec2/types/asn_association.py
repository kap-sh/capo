"""Generated from Smithy shape ``com.amazonaws.ec2#AsnAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.asn_association_state
    import capo_ec2.types.string


class AsnAssociation(TypedDict, closed=True):
    asn: NotRequired["capo_ec2.types.string.String"]
    """<p>The association's ASN.</p>"""
    cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The association's CIDR.</p>"""
    status_message: NotRequired["capo_ec2.types.string.String"]
    """<p>The association's status message.</p>"""
    state: NotRequired["capo_ec2.types.asn_association_state.AsnAssociationState"]
    """<p>The association's state.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AsnAssociation:
    out: AsnAssociation = {}  # type: ignore[typeddict-item]
    child_asn = el.find("asn")
    if child_asn is not None:
        out["asn"] = str(child_asn.text or "")
    child_cidr = el.find("cidr")
    if child_cidr is not None:
        out["cidr"] = str(child_cidr.text or "")
    child_status_message = el.find("statusMessage")
    if child_status_message is not None:
        out["status_message"] = str(child_status_message.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.asn_association_state

        out["state"] = capo_ec2.types.asn_association_state._deserialize_ec2_query(
            child_state
        )
    return out
