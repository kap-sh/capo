"""Generated from Smithy shape ``com.amazonaws.kendra#DocumentAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.document_attribute

DocumentAttributeList: TypeAlias = list[
    "capo_kendra.types.document_attribute.DocumentAttribute"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DocumentAttributeList) -> list:
    import capo_kendra.types.document_attribute

    out: list = []
    for item in value:
        out.append(capo_kendra.types.document_attribute._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> DocumentAttributeList:
    import capo_kendra.types.document_attribute

    out: DocumentAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.document_attribute._deserialize_aws_json_1_1(item))
    return out
