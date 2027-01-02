"""Generated from Smithy shape ``com.amazonaws.cloudfront#Method``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

Method: TypeAlias = Literal[
    "GET",
    "HEAD",
    "POST",
    "PUT",
    "PATCH",
    "OPTIONS",
    "DELETE",
]


# --- restXml ser/de ---
def _to_xml_text(value: Method) -> str:
    return value


def _from_xml_text(text: str) -> Method:
    return cast(Method, text)


def _serialize_xml(value: Method, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> Method:
    return _from_xml_text(el.text or "")
