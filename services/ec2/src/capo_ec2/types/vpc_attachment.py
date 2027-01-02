"""Generated from Smithy shape ``com.amazonaws.ec2#VpcAttachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.attachment_status
    import capo_ec2.types.string


class VpcAttachment(TypedDict, closed=True):
    vpc_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the VPC.</p>"""
    state: NotRequired["capo_ec2.types.attachment_status.AttachmentStatus"]
    """<p>The current state of the attachment.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpcAttachment:
    out: VpcAttachment = {}  # type: ignore[typeddict-item]
    child_vpc_id = el.find("vpcId")
    if child_vpc_id is not None:
        out["vpc_id"] = str(child_vpc_id.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.attachment_status

        out["state"] = capo_ec2.types.attachment_status._deserialize_ec2_query(
            child_state
        )
    return out
