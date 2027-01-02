"""Generated from Smithy shape ``com.amazonaws.dynamodb#BatchGetResponseMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.item_list
    import capo_dynamodb.types.table_arn

BatchGetResponseMap: TypeAlias = dict[
    "capo_dynamodb.types.table_arn.TableArn", "capo_dynamodb.types.item_list.ItemList"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchGetResponseMap:
    out: BatchGetResponseMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_dynamodb.types.item_list

        out[key] = capo_dynamodb.types.item_list._deserialize_aws_json_1_0(value)
    return out
