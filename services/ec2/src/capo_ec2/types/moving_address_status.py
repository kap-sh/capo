"""Generated from Smithy shape ``com.amazonaws.ec2#MovingAddressStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.move_status
    import capo_ec2.types.string


class MovingAddressStatus(TypedDict, closed=True):
    move_status: NotRequired["capo_ec2.types.move_status.MoveStatus"]
    """<p>The status of the Elastic IP address that's being moved or restored.</p>"""
    public_ip: NotRequired["capo_ec2.types.string.String"]
    """<p>The Elastic IP address.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> MovingAddressStatus:
    out: MovingAddressStatus = {}  # type: ignore[typeddict-item]
    child_move_status = el.find("moveStatus")
    if child_move_status is not None:
        import capo_ec2.types.move_status

        out["move_status"] = capo_ec2.types.move_status._deserialize_ec2_query(
            child_move_status
        )
    child_public_ip = el.find("publicIp")
    if child_public_ip is not None:
        out["public_ip"] = str(child_public_ip.text or "")
    return out
