"""Generated from Smithy shape ``com.amazonaws.cloudfront#FunctionBlob``."""

import base64
from typing import TypeAlias

from capo_cloudfront._protocol.xml import Element, SubElement

FunctionBlob: TypeAlias = bytes


# --- restXml ser/de ---
def _to_xml_text(value: FunctionBlob) -> str:
    return base64.b64encode(value).decode("ascii")


def _from_xml_text(text: str) -> FunctionBlob:
    return base64.b64decode(text)


def _serialize_xml(value: FunctionBlob, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> FunctionBlob:
    return _from_xml_text(el.text or "")
