"""Generated from Smithy shape ``com.amazonaws.s3control#NoncurrentVersionTransitionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.noncurrent_version_transition

NoncurrentVersionTransitionList: TypeAlias = list[
    "capo_s3_control.types.noncurrent_version_transition.NoncurrentVersionTransition"
]


# --- restXml ser/de ---
def _serialize_xml(
    value: NoncurrentVersionTransitionList, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_s3_control.types.noncurrent_version_transition

        capo_s3_control.types.noncurrent_version_transition._serialize_xml(
            item, el, "NoncurrentVersionTransition"
        )


def _deserialize_xml(el: Element) -> NoncurrentVersionTransitionList:
    import capo_s3_control.types.noncurrent_version_transition

    out: NoncurrentVersionTransitionList = []
    for child in el.findall("NoncurrentVersionTransition"):
        out.append(
            capo_s3_control.types.noncurrent_version_transition._deserialize_xml(child)
        )
    return out


def _serialize_xml_flat(
    value: NoncurrentVersionTransitionList, parent: Element, tag: str
) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_s3_control.types.noncurrent_version_transition

        capo_s3_control.types.noncurrent_version_transition._serialize_xml(
            item, parent, tag
        )


def _deserialize_xml_flat(parent: Element, tag: str) -> NoncurrentVersionTransitionList:
    import capo_s3_control.types.noncurrent_version_transition

    out: NoncurrentVersionTransitionList = []
    for child in parent.findall(tag):
        out.append(
            capo_s3_control.types.noncurrent_version_transition._deserialize_xml(child)
        )
    return out
