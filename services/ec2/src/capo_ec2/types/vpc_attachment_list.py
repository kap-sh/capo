"""Generated from Smithy shape ``com.amazonaws.ec2#VpcAttachmentList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpc_attachment

VpcAttachmentList: TypeAlias = list["capo_ec2.types.vpc_attachment.VpcAttachment"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpcAttachmentList:
    import capo_ec2.types.vpc_attachment

    out: VpcAttachmentList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.vpc_attachment._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> VpcAttachmentList:
    import capo_ec2.types.vpc_attachment

    out: VpcAttachmentList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.vpc_attachment._deserialize_ec2_query(child))
    return out
