"""Generated from Smithy shape ``com.amazonaws.s3#InventoryIncludedObjectVersions``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

InventoryIncludedObjectVersions: TypeAlias = Literal[
    "All",
    "Current",
]


# --- restXml ser/de ---
def _to_xml_text(value: InventoryIncludedObjectVersions) -> str:
    return value


def _from_xml_text(text: str) -> InventoryIncludedObjectVersions:
    return cast(InventoryIncludedObjectVersions, text)


def _serialize_xml(
    value: InventoryIncludedObjectVersions, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> InventoryIncludedObjectVersions:
    return _from_xml_text(el.text or "")
