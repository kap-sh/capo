"""Generated from Smithy shape ``com.amazonaws.s3#DataRedundancy``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

DataRedundancy: TypeAlias = Literal[
    "SingleAvailabilityZone",
    "SingleLocalZone",
]


# --- restXml ser/de ---
def _to_xml_text(value: DataRedundancy) -> str:
    return value


def _serialize_xml(value: DataRedundancy, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
