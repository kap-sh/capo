"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateFieldLevelEncryptionConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.field_level_encryption_config


class CreateFieldLevelEncryptionConfigRequest(TypedDict, closed=True):
    field_level_encryption_config: (
        "capo_cloudfront.types.field_level_encryption_config.FieldLevelEncryptionConfig"
    )
    """<p>The request to create a new field-level encryption configuration.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateFieldLevelEncryptionConfigRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.field_level_encryption_config

    capo_cloudfront.types.field_level_encryption_config._serialize_xml(
        value["field_level_encryption_config"], el, "FieldLevelEncryptionConfig"
    )
