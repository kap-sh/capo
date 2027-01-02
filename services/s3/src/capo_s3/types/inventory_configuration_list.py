"""Generated from Smithy shape ``com.amazonaws.s3#InventoryConfigurationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.inventory_configuration

InventoryConfigurationList: TypeAlias = list[
    "capo_s3.types.inventory_configuration.InventoryConfiguration"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> InventoryConfigurationList:
    import capo_s3.types.inventory_configuration

    out: InventoryConfigurationList = []
    for child in el.findall("member"):
        out.append(capo_s3.types.inventory_configuration._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> InventoryConfigurationList:
    import capo_s3.types.inventory_configuration

    out: InventoryConfigurationList = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.inventory_configuration._deserialize_xml(child))
    return out


def _redact_sensitive(value: InventoryConfigurationList) -> list[Any]:
    import capo_s3.types.inventory_configuration

    return [
        capo_s3.types.inventory_configuration._redact_sensitive(item) for item in value
    ]
