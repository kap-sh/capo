"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListFieldLevelEncryptionConfigsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.field_level_encryption_list


class ListFieldLevelEncryptionConfigsResult(TypedDict, closed=True):
    field_level_encryption_list: NotRequired[
        "capo_cloudfront.types.field_level_encryption_list.FieldLevelEncryptionList"
    ]
    """<p>Returns a list of all field-level encryption configurations that have been created in CloudFront for this account.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListFieldLevelEncryptionConfigsResult:
    out: ListFieldLevelEncryptionConfigsResult = {}  # type: ignore[typeddict-item]
    child_field_level_encryption_list = el.find("FieldLevelEncryptionList")
    if child_field_level_encryption_list is not None:
        import capo_cloudfront.types.field_level_encryption_list

        out["field_level_encryption_list"] = (
            capo_cloudfront.types.field_level_encryption_list._deserialize_xml(
                child_field_level_encryption_list
            )
        )
    return out
