"""Generated from Smithy shape ``com.amazonaws.dynamodb#SecondaryIndexesCapacityMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.capacity
    import capo_dynamodb.types.index_name

SecondaryIndexesCapacityMap: TypeAlias = dict[
    "capo_dynamodb.types.index_name.IndexName", "capo_dynamodb.types.capacity.Capacity"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SecondaryIndexesCapacityMap:
    out: SecondaryIndexesCapacityMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_dynamodb.types.capacity

        out[key] = capo_dynamodb.types.capacity._deserialize_aws_json_1_0(value)
    return out
