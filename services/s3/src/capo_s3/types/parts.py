"""Generated from Smithy shape ``com.amazonaws.s3#Parts``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.part

Parts: TypeAlias = list["capo_s3.types.part.Part"]


# --- restXml ser/de ---
def deserialize_xml(el: Element) -> Parts:
    import capo_s3.types.part

    out: Parts = []
    for child in el.findall("member"):
        out.append(capo_s3.types.part.deserialize_xml(child))
    return out


def deserialize_xml_flat(parent: Element, tag: str) -> Parts:
    import capo_s3.types.part

    out: Parts = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.part.deserialize_xml(child))
    return out
