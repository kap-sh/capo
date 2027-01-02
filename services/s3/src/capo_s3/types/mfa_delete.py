"""Generated from Smithy shape ``com.amazonaws.s3#MFADelete``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

MFADelete: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restXml ser/de ---
def _to_xml_text(value: MFADelete) -> str:
    return value


def _serialize_xml(value: MFADelete, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
