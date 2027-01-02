"""Generated from Smithy shape ``com.amazonaws.cloudfront#FunctionEventObject``."""

import base64
from typing import TypeAlias

from capo_cloudfront._protocol.xml import Element, SubElement

FunctionEventObject: TypeAlias = bytes


# --- restXml ser/de ---
def _to_xml_text(value: FunctionEventObject) -> str:
    return base64.b64encode(value).decode("ascii")


def _serialize_xml(value: FunctionEventObject, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
