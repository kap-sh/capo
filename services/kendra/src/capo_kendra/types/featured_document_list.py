"""Generated from Smithy shape ``com.amazonaws.kendra#FeaturedDocumentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.featured_document

FeaturedDocumentList: TypeAlias = list[
    "capo_kendra.types.featured_document.FeaturedDocument"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FeaturedDocumentList) -> list:
    import capo_kendra.types.featured_document

    out: list = []
    for item in value:
        out.append(capo_kendra.types.featured_document._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> FeaturedDocumentList:
    import capo_kendra.types.featured_document

    out: FeaturedDocumentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.featured_document._deserialize_aws_json_1_1(item))
    return out
