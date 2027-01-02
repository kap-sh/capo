"""Generated from Smithy shape ``com.amazonaws.s3#DeletedObjects``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.deleted_object

DeletedObjects: TypeAlias = list["capo_s3.types.deleted_object.DeletedObject"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DeletedObjects:
    import capo_s3.types.deleted_object

    out: DeletedObjects = []
    for child in el.findall("member"):
        out.append(capo_s3.types.deleted_object._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> DeletedObjects:
    import capo_s3.types.deleted_object

    out: DeletedObjects = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.deleted_object._deserialize_xml(child))
    return out
