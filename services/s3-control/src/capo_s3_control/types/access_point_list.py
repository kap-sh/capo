"""Generated from Smithy shape ``com.amazonaws.s3control#AccessPointList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.access_point

AccessPointList: TypeAlias = list["capo_s3_control.types.access_point.AccessPoint"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> AccessPointList:
    import capo_s3_control.types.access_point

    out: AccessPointList = []
    for child in el.findall("AccessPoint"):
        out.append(capo_s3_control.types.access_point._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> AccessPointList:
    import capo_s3_control.types.access_point

    out: AccessPointList = []
    for child in parent.findall(tag):
        out.append(capo_s3_control.types.access_point._deserialize_xml(child))
    return out
