"""Generated from Smithy shape ``com.amazonaws.cloudfront#FieldLevelEncryptionProfileSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.field_level_encryption_profile_summary

FieldLevelEncryptionProfileSummaryList: TypeAlias = list[
    "capo_cloudfront.types.field_level_encryption_profile_summary.FieldLevelEncryptionProfileSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> FieldLevelEncryptionProfileSummaryList:
    import capo_cloudfront.types.field_level_encryption_profile_summary

    out: FieldLevelEncryptionProfileSummaryList = []
    for child in el.findall("FieldLevelEncryptionProfileSummary"):
        out.append(
            capo_cloudfront.types.field_level_encryption_profile_summary._deserialize_xml(
                child
            )
        )
    return out


def _deserialize_xml_flat(
    parent: Element, tag: str
) -> FieldLevelEncryptionProfileSummaryList:
    import capo_cloudfront.types.field_level_encryption_profile_summary

    out: FieldLevelEncryptionProfileSummaryList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudfront.types.field_level_encryption_profile_summary._deserialize_xml(
                child
            )
        )
    return out
