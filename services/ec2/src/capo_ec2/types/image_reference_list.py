"""Generated from Smithy shape ``com.amazonaws.ec2#ImageReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.image_reference

ImageReferenceList: TypeAlias = list["capo_ec2.types.image_reference.ImageReference"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ImageReferenceList:
    import capo_ec2.types.image_reference

    out: ImageReferenceList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.image_reference._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> ImageReferenceList:
    import capo_ec2.types.image_reference

    out: ImageReferenceList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.image_reference._deserialize_ec2_query(child))
    return out
