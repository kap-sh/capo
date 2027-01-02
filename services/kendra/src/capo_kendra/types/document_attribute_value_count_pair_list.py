"""Generated from Smithy shape ``com.amazonaws.kendra#DocumentAttributeValueCountPairList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.document_attribute_value_count_pair

DocumentAttributeValueCountPairList: TypeAlias = list[
    "capo_kendra.types.document_attribute_value_count_pair.DocumentAttributeValueCountPair"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DocumentAttributeValueCountPairList:
    import capo_kendra.types.document_attribute_value_count_pair

    out: DocumentAttributeValueCountPairList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.document_attribute_value_count_pair._deserialize_aws_json_1_1(
                item
            )
        )
    return out
