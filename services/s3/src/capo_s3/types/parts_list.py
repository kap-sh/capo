"""Generated from Smithy shape ``com.amazonaws.s3#PartsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.object_part

PartsList: TypeAlias = list["capo_s3.types.object_part.ObjectPart"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> PartsList:
    import capo_s3.types.object_part

    out: PartsList = []
    for child in el.findall("member"):
        out.append(capo_s3.types.object_part._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> PartsList:
    import capo_s3.types.object_part

    out: PartsList = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.object_part._deserialize_xml(child))
    return out
