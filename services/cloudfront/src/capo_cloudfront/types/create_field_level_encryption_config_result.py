"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateFieldLevelEncryptionConfigResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.field_level_encryption
    import capo_cloudfront.types.string


class CreateFieldLevelEncryptionConfigResult(TypedDict, closed=True):
    field_level_encryption: NotRequired[
        "capo_cloudfront.types.field_level_encryption.FieldLevelEncryption"
    ]
    """<p>Returned when you create a new field-level encryption configuration.</p>"""
    location: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The fully qualified URI of the new configuration resource just created.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version of the field level encryption configuration. For example: <code>E2QWRUHAPOMQZL</code>.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateFieldLevelEncryptionConfigResult:
    out: CreateFieldLevelEncryptionConfigResult = {}  # type: ignore[typeddict-item]
    child_field_level_encryption = el.find("FieldLevelEncryption")
    if child_field_level_encryption is not None:
        import capo_cloudfront.types.field_level_encryption

        out["field_level_encryption"] = (
            capo_cloudfront.types.field_level_encryption._deserialize_xml(
                child_field_level_encryption
            )
        )
    return out
