"""Generated from Smithy shape ``com.amazonaws.s3control#RequestedJobStatus``."""

from typing import Literal, TypeAlias

from capo_s3_control._protocol.xml import Element, SubElement

RequestedJobStatus: TypeAlias = Literal[
    "Cancelled",
    "Ready",
]


# --- restXml ser/de ---
def _to_xml_text(value: RequestedJobStatus) -> str:
    return value


def _serialize_xml(value: RequestedJobStatus, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
