"""Generated from Smithy shape ``com.amazonaws.ec2#ImageProviderList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.image_provider

ImageProviderList: TypeAlias = list["capo_ec2.types.image_provider.ImageProvider"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ImageProviderList:
    out: ImageProviderList = []
    for child in el.findall("item"):
        out.append(str(child.text or ""))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> ImageProviderList:
    out: ImageProviderList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
