"""Generated from Smithy shape ``com.amazonaws.kendra#DocumentAttributeKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.document_attribute_key

DocumentAttributeKeyList: TypeAlias = list[
    "capo_kendra.types.document_attribute_key.DocumentAttributeKey"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DocumentAttributeKeyList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> DocumentAttributeKeyList:
    return [item for item in data if item is not None]
