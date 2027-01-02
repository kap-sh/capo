"""Generated from Smithy shape ``com.amazonaws.cloudfront#ViewerMtlsMode``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

ViewerMtlsMode: TypeAlias = Literal[
    "required",
    "optional",
    "passthrough",
]


# --- restXml ser/de ---
def _to_xml_text(value: ViewerMtlsMode) -> str:
    return value


def _from_xml_text(text: str) -> ViewerMtlsMode:
    return cast(ViewerMtlsMode, text)


def _serialize_xml(value: ViewerMtlsMode, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ViewerMtlsMode:
    return _from_xml_text(el.text or "")
