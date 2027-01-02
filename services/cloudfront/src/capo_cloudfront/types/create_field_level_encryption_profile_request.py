"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateFieldLevelEncryptionProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.field_level_encryption_profile_config


class CreateFieldLevelEncryptionProfileRequest(TypedDict, closed=True):
    field_level_encryption_profile_config: "capo_cloudfront.types.field_level_encryption_profile_config.FieldLevelEncryptionProfileConfig"
    """<p>The request to create a field-level encryption profile.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateFieldLevelEncryptionProfileRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.field_level_encryption_profile_config

    capo_cloudfront.types.field_level_encryption_profile_config._serialize_xml(
        value["field_level_encryption_profile_config"],
        el,
        "FieldLevelEncryptionProfileConfig",
    )
