"""Generated from Smithy shape ``com.amazonaws.s3#MetadataConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.annotation_table_configuration
    import capo_s3.types.inventory_table_configuration
    import capo_s3.types.journal_table_configuration


class MetadataConfiguration(TypedDict, closed=True):
    journal_table_configuration: (
        "capo_s3.types.journal_table_configuration.JournalTableConfiguration"
    )
    """<p> The journal table configuration for a metadata configuration. </p>"""
    inventory_table_configuration: NotRequired[
        "capo_s3.types.inventory_table_configuration.InventoryTableConfiguration"
    ]
    """<p> The inventory table configuration for a metadata configuration. </p>"""
    annotation_table_configuration: NotRequired[
        "capo_s3.types.annotation_table_configuration.AnnotationTableConfiguration"
    ]
    """<p>Optional annotation table configuration to include with the metadata configuration.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: MetadataConfiguration, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.journal_table_configuration

    capo_s3.types.journal_table_configuration._serialize_xml(
        value["journal_table_configuration"], el, "JournalTableConfiguration"
    )
    if "inventory_table_configuration" in value:
        import capo_s3.types.inventory_table_configuration

        capo_s3.types.inventory_table_configuration._serialize_xml(
            value["inventory_table_configuration"], el, "InventoryTableConfiguration"
        )
    if "annotation_table_configuration" in value:
        import capo_s3.types.annotation_table_configuration

        capo_s3.types.annotation_table_configuration._serialize_xml(
            value["annotation_table_configuration"], el, "AnnotationTableConfiguration"
        )
