"""Generated from Smithy shape ``com.amazonaws.cloudfront#ValidationTokenHost``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

ValidationTokenHost: TypeAlias = Literal[
    "cloudfront",
    "self-hosted",
]


# --- restXml ser/de ---
def _to_xml_text(value: ValidationTokenHost) -> str:
    return value


def _from_xml_text(text: str) -> ValidationTokenHost:
    return cast(ValidationTokenHost, text)


def _serialize_xml(value: ValidationTokenHost, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ValidationTokenHost:
    return _from_xml_text(el.text or "")
