"""Generated from Smithy shape ``com.amazonaws.s3#AnnotationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.annotation_entry

AnnotationList: TypeAlias = list["capo_s3.types.annotation_entry.AnnotationEntry"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> AnnotationList:
    import capo_s3.types.annotation_entry

    out: AnnotationList = []
    for child in el.findall("AnnotationEntry"):
        out.append(capo_s3.types.annotation_entry._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> AnnotationList:
    import capo_s3.types.annotation_entry

    out: AnnotationList = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.annotation_entry._deserialize_xml(child))
    return out
