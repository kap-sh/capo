"""Generated from Smithy shape ``com.amazonaws.ec2#DisassociateClientVpnTargetNetworkResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.association_status
    import capo_ec2.types.string


class DisassociateClientVpnTargetNetworkResult(TypedDict, closed=True):
    association_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the target network association.</p>"""
    status: NotRequired["capo_ec2.types.association_status.AssociationStatus"]
    """<p>The current state of the target network association.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DisassociateClientVpnTargetNetworkResult:
    out: DisassociateClientVpnTargetNetworkResult = {}  # type: ignore[typeddict-item]
    child_association_id = el.find("associationId")
    if child_association_id is not None:
        out["association_id"] = str(child_association_id.text or "")
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.association_status

        out["status"] = capo_ec2.types.association_status._deserialize_ec2_query(
            child_status
        )
    return out
