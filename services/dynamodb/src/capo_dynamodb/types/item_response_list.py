"""Generated from Smithy shape ``com.amazonaws.dynamodb#ItemResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.item_response

ItemResponseList: TypeAlias = list["capo_dynamodb.types.item_response.ItemResponse"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ItemResponseList:
    import capo_dynamodb.types.item_response

    out: ItemResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dynamodb.types.item_response._deserialize_aws_json_1_0(item))
    return out
