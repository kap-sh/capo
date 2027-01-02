"""Generated from Smithy shape ``com.amazonaws.ec2#VpcPeeringConnectionStateReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.vpc_peering_connection_state_reason_code


class VpcPeeringConnectionStateReason(TypedDict, closed=True):
    code: NotRequired[
        "capo_ec2.types.vpc_peering_connection_state_reason_code.VpcPeeringConnectionStateReasonCode"
    ]
    """<p>The status of the VPC peering connection.</p>"""
    message: NotRequired["capo_ec2.types.string.String"]
    """<p>A message that provides more information about the status, if applicable.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpcPeeringConnectionStateReason:
    out: VpcPeeringConnectionStateReason = {}  # type: ignore[typeddict-item]
    child_code = el.find("code")
    if child_code is not None:
        import capo_ec2.types.vpc_peering_connection_state_reason_code

        out["code"] = (
            capo_ec2.types.vpc_peering_connection_state_reason_code._deserialize_ec2_query(
                child_code
            )
        )
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out
