"""Generated from Smithy shape ``com.amazonaws.s3#TableSseAlgorithm``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

TableSseAlgorithm: TypeAlias = Literal[
    "aws:kms",
    "AES256",
]


# --- restXml ser/de ---
def _to_xml_text(value: TableSseAlgorithm) -> str:
    return value


def _serialize_xml(value: TableSseAlgorithm, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
