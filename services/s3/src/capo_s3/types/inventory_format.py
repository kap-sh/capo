"""Generated from Smithy shape ``com.amazonaws.s3#InventoryFormat``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

InventoryFormat: TypeAlias = Literal[
    "CSV",
    "ORC",
    "Parquet",
]


# --- restXml ser/de ---
def _to_xml_text(value: InventoryFormat) -> str:
    return value


def _from_xml_text(text: str) -> InventoryFormat:
    return cast(InventoryFormat, text)


def _serialize_xml(value: InventoryFormat, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> InventoryFormat:
    return _from_xml_text(el.text or "")
