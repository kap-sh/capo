"""Generated from Smithy shape ``com.amazonaws.cloudfront#FunctionStage``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

FunctionStage: TypeAlias = Literal[
    "DEVELOPMENT",
    "LIVE",
]


# --- restXml ser/de ---
def _to_xml_text(value: FunctionStage) -> str:
    return value


def _from_xml_text(text: str) -> FunctionStage:
    return cast(FunctionStage, text)


def _serialize_xml(value: FunctionStage, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> FunctionStage:
    return _from_xml_text(el.text or "")
