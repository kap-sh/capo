"""Generated from Smithy shape ``com.amazonaws.s3#ObjectVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.object_version

ObjectVersionList: TypeAlias = list["capo_s3.types.object_version.ObjectVersion"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ObjectVersionList:
    import capo_s3.types.object_version

    out: ObjectVersionList = []
    for child in el.findall("member"):
        out.append(capo_s3.types.object_version._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> ObjectVersionList:
    import capo_s3.types.object_version

    out: ObjectVersionList = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.object_version._deserialize_xml(child))
    return out
