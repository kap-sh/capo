"""Generated from Smithy shape ``com.amazonaws.cloudfront#FunctionRuntime``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

FunctionRuntime: TypeAlias = Literal[
    "cloudfront-js-1.0",
    "cloudfront-js-2.0",
]


# --- restXml ser/de ---
def _to_xml_text(value: FunctionRuntime) -> str:
    return value


def _from_xml_text(text: str) -> FunctionRuntime:
    return cast(FunctionRuntime, text)


def _serialize_xml(value: FunctionRuntime, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> FunctionRuntime:
    return _from_xml_text(el.text or "")
