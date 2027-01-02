"""Generated from Smithy shape ``com.amazonaws.cloudfront#ResponseHeadersPolicyAccessControlAllowMethodsValues``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

ResponseHeadersPolicyAccessControlAllowMethodsValues: TypeAlias = Literal[
    "GET",
    "POST",
    "OPTIONS",
    "PUT",
    "DELETE",
    "PATCH",
    "HEAD",
    "ALL",
]


# --- restXml ser/de ---
def _to_xml_text(value: ResponseHeadersPolicyAccessControlAllowMethodsValues) -> str:
    return value


def _from_xml_text(text: str) -> ResponseHeadersPolicyAccessControlAllowMethodsValues:
    return cast(ResponseHeadersPolicyAccessControlAllowMethodsValues, text)


def _serialize_xml(
    value: ResponseHeadersPolicyAccessControlAllowMethodsValues,
    parent: Element,
    tag: str,
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(
    el: Element,
) -> ResponseHeadersPolicyAccessControlAllowMethodsValues:
    return _from_xml_text(el.text or "")
