"""Generated from Smithy shape ``com.amazonaws.cloudfront#FieldLevelEncryptionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.field_level_encryption_summary

FieldLevelEncryptionSummaryList: TypeAlias = list[
    "capo_cloudfront.types.field_level_encryption_summary.FieldLevelEncryptionSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> FieldLevelEncryptionSummaryList:
    import capo_cloudfront.types.field_level_encryption_summary

    out: FieldLevelEncryptionSummaryList = []
    for child in el.findall("FieldLevelEncryptionSummary"):
        out.append(
            capo_cloudfront.types.field_level_encryption_summary._deserialize_xml(child)
        )
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> FieldLevelEncryptionSummaryList:
    import capo_cloudfront.types.field_level_encryption_summary

    out: FieldLevelEncryptionSummaryList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudfront.types.field_level_encryption_summary._deserialize_xml(child)
        )
    return out
