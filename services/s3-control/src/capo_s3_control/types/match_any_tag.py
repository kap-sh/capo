"""Generated from Smithy shape ``com.amazonaws.s3control#MatchAnyTag``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.s3_tag

MatchAnyTag: TypeAlias = list["capo_s3_control.types.s3_tag.S3Tag"]


# --- restXml ser/de ---
def _serialize_xml(value: MatchAnyTag, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_s3_control.types.s3_tag

        capo_s3_control.types.s3_tag._serialize_xml(item, el, "Tag")


def _deserialize_xml(el: Element) -> MatchAnyTag:
    import capo_s3_control.types.s3_tag

    out: MatchAnyTag = []
    for child in el.findall("Tag"):
        out.append(capo_s3_control.types.s3_tag._deserialize_xml(child))
    return out


def _serialize_xml_flat(value: MatchAnyTag, parent: Element, tag: str) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_s3_control.types.s3_tag

        capo_s3_control.types.s3_tag._serialize_xml(item, parent, tag)


def _deserialize_xml_flat(parent: Element, tag: str) -> MatchAnyTag:
    import capo_s3_control.types.s3_tag

    out: MatchAnyTag = []
    for child in parent.findall(tag):
        out.append(capo_s3_control.types.s3_tag._deserialize_xml(child))
    return out
