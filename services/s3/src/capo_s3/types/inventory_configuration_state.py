"""Generated from Smithy shape ``com.amazonaws.s3#InventoryConfigurationState``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

InventoryConfigurationState: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restXml ser/de ---
def _to_xml_text(value: InventoryConfigurationState) -> str:
    return value


def _from_xml_text(text: str) -> InventoryConfigurationState:
    return cast(InventoryConfigurationState, text)


def _serialize_xml(
    value: InventoryConfigurationState, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> InventoryConfigurationState:
    return _from_xml_text(el.text or "")
