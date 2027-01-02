"""Generated from Smithy shape ``com.amazonaws.s3#OptionalObjectAttributes``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

OptionalObjectAttributes: TypeAlias = Literal["RestoreStatus",]


# --- restXml ser/de ---
def _to_xml_text(value: OptionalObjectAttributes) -> str:
    return value


def _serialize_xml(value: OptionalObjectAttributes, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
