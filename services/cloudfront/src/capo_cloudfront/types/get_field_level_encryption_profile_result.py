"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetFieldLevelEncryptionProfileResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.field_level_encryption_profile
    import capo_cloudfront.types.string


class GetFieldLevelEncryptionProfileResult(TypedDict, closed=True):
    field_level_encryption_profile: NotRequired[
        "capo_cloudfront.types.field_level_encryption_profile.FieldLevelEncryptionProfile"
    ]
    """<p>Return the field-level encryption profile information.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version of the field level encryption profile. For example: <code>E2QWRUHAPOMQZL</code>.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetFieldLevelEncryptionProfileResult:
    out: GetFieldLevelEncryptionProfileResult = {}  # type: ignore[typeddict-item]
    child_field_level_encryption_profile = el.find("FieldLevelEncryptionProfile")
    if child_field_level_encryption_profile is not None:
        import capo_cloudfront.types.field_level_encryption_profile

        out["field_level_encryption_profile"] = (
            capo_cloudfront.types.field_level_encryption_profile._deserialize_xml(
                child_field_level_encryption_profile
            )
        )
    return out
