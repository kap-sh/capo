"""Generated from Smithy shape ``com.amazonaws.s3#QuoteFields``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

QuoteFields: TypeAlias = Literal[
    "ALWAYS",
    "ASNEEDED",
]


# --- restXml ser/de ---
def _to_xml_text(value: QuoteFields) -> str:
    return value


def _serialize_xml(value: QuoteFields, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
