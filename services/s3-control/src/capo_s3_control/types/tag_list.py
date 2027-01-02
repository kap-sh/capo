"""Generated from Smithy shape ``com.amazonaws.s3control#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.tag

TagList: TypeAlias = list["capo_s3_control.types.tag.Tag"]


# --- restXml ser/de ---
def _serialize_xml(value: TagList, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_s3_control.types.tag

        capo_s3_control.types.tag._serialize_xml(item, el, "Tag")


def _deserialize_xml(el: Element) -> TagList:
    import capo_s3_control.types.tag

    out: TagList = []
    for child in el.findall("Tag"):
        out.append(capo_s3_control.types.tag._deserialize_xml(child))
    return out


def _serialize_xml_flat(value: TagList, parent: Element, tag: str) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_s3_control.types.tag

        capo_s3_control.types.tag._serialize_xml(item, parent, tag)


def _deserialize_xml_flat(parent: Element, tag: str) -> TagList:
    import capo_s3_control.types.tag

    out: TagList = []
    for child in parent.findall(tag):
        out.append(capo_s3_control.types.tag._deserialize_xml(child))
    return out
