"""Generated from Smithy shape ``com.amazonaws.s3#ParquetInput``."""

from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element, SubElement


class ParquetInput(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _serialize_xml(value: ParquetInput, parent: Element, tag: str) -> None:
    SubElement(parent, tag)
