"""Generated from Smithy shape ``com.amazonaws.dynamodb#LocalSecondaryIndexList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.local_secondary_index

LocalSecondaryIndexList: TypeAlias = list[
    "capo_dynamodb.types.local_secondary_index.LocalSecondaryIndex"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LocalSecondaryIndexList) -> list:
    import capo_dynamodb.types.local_secondary_index

    out: list = []
    for item in value:
        out.append(
            capo_dynamodb.types.local_secondary_index._serialize_aws_json_1_0(item)
        )
    return out
