"""Generated from Smithy shape ``com.amazonaws.s3#JournalTableConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.metadata_table_encryption_configuration
    import capo_s3.types.record_expiration


class JournalTableConfiguration(TypedDict, closed=True):
    record_expiration: "capo_s3.types.record_expiration.RecordExpiration"
    """<p> The journal table record expiration settings for the journal table. </p>"""
    encryption_configuration: NotRequired[
        "capo_s3.types.metadata_table_encryption_configuration.MetadataTableEncryptionConfiguration"
    ]
    """<p> The encryption configuration for the journal table. </p>"""


# --- restXml ser/de ---
def _serialize_xml(value: JournalTableConfiguration, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.record_expiration

    capo_s3.types.record_expiration._serialize_xml(
        value["record_expiration"], el, "RecordExpiration"
    )
    if "encryption_configuration" in value:
        import capo_s3.types.metadata_table_encryption_configuration

        capo_s3.types.metadata_table_encryption_configuration._serialize_xml(
            value["encryption_configuration"], el, "EncryptionConfiguration"
        )
