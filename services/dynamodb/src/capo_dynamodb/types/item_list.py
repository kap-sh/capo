"""Generated from Smithy shape ``com.amazonaws.dynamodb#ItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.attribute_map

ItemList: TypeAlias = list["capo_dynamodb.types.attribute_map.AttributeMap"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ItemList:
    import capo_dynamodb.types.attribute_map

    out: ItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dynamodb.types.attribute_map._deserialize_aws_json_1_0(item))
    return out
