"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetFieldLevelEncryptionProfileConfigResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.field_level_encryption_profile_config
    import capo_cloudfront.types.string


class GetFieldLevelEncryptionProfileConfigResult(TypedDict, closed=True):
    field_level_encryption_profile_config: NotRequired[
        "capo_cloudfront.types.field_level_encryption_profile_config.FieldLevelEncryptionProfileConfig"
    ]
    """<p>Return the field-level encryption profile configuration information.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version of the field-level encryption profile configuration result. For example: <code>E2QWRUHAPOMQZL</code>.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetFieldLevelEncryptionProfileConfigResult:
    out: GetFieldLevelEncryptionProfileConfigResult = {}  # type: ignore[typeddict-item]
    child_field_level_encryption_profile_config = el.find(
        "FieldLevelEncryptionProfileConfig"
    )
    if child_field_level_encryption_profile_config is not None:
        import capo_cloudfront.types.field_level_encryption_profile_config

        out["field_level_encryption_profile_config"] = (
            capo_cloudfront.types.field_level_encryption_profile_config._deserialize_xml(
                child_field_level_encryption_profile_config
            )
        )
    return out
