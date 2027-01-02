"""Generated from Smithy shape ``com.amazonaws.s3#InventoryTableConfigurationUpdates``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.inventory_configuration_state
    import capo_s3.types.metadata_table_encryption_configuration


class InventoryTableConfigurationUpdates(TypedDict, closed=True):
    configuration_state: (
        "capo_s3.types.inventory_configuration_state.InventoryConfigurationState"
    )
    """<p> The configuration state of the inventory table, indicating whether the inventory table is enabled or disabled. </p>"""
    encryption_configuration: NotRequired[
        "capo_s3.types.metadata_table_encryption_configuration.MetadataTableEncryptionConfiguration"
    ]
    """<p> The encryption configuration for the inventory table. </p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: InventoryTableConfigurationUpdates, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.inventory_configuration_state

    capo_s3.types.inventory_configuration_state._serialize_xml(
        value["configuration_state"], el, "ConfigurationState"
    )
    if "encryption_configuration" in value:
        import capo_s3.types.metadata_table_encryption_configuration

        capo_s3.types.metadata_table_encryption_configuration._serialize_xml(
            value["encryption_configuration"], el, "EncryptionConfiguration"
        )
