"""Generated from Smithy shape ``com.amazonaws.dynamodb#LocalSecondaryIndexDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.local_secondary_index_description

LocalSecondaryIndexDescriptionList: TypeAlias = list[
    "capo_dynamodb.types.local_secondary_index_description.LocalSecondaryIndexDescription"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> LocalSecondaryIndexDescriptionList:
    import capo_dynamodb.types.local_secondary_index_description

    out: LocalSecondaryIndexDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dynamodb.types.local_secondary_index_description._deserialize_aws_json_1_0(
                item
            )
        )
    return out
