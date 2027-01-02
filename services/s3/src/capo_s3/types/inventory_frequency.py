"""Generated from Smithy shape ``com.amazonaws.s3#InventoryFrequency``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

InventoryFrequency: TypeAlias = Literal[
    "Daily",
    "Weekly",
]


# --- restXml ser/de ---
def _to_xml_text(value: InventoryFrequency) -> str:
    return value


def _from_xml_text(text: str) -> InventoryFrequency:
    return cast(InventoryFrequency, text)


def _serialize_xml(value: InventoryFrequency, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> InventoryFrequency:
    return _from_xml_text(el.text or "")
