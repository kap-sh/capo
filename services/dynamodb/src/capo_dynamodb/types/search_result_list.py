"""Generated from Smithy shape ``com.amazonaws.dynamodb#SearchResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.search_result_item

SearchResultList: TypeAlias = list[
    "capo_dynamodb.types.search_result_item.SearchResultItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SearchResultList:
    import capo_dynamodb.types.search_result_item

    out: SearchResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dynamodb.types.search_result_item._deserialize_aws_json_1_0(item)
        )
    return out
