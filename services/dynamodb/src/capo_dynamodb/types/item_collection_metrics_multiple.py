"""Generated from Smithy shape ``com.amazonaws.dynamodb#ItemCollectionMetricsMultiple``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.item_collection_metrics

ItemCollectionMetricsMultiple: TypeAlias = list[
    "capo_dynamodb.types.item_collection_metrics.ItemCollectionMetrics"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ItemCollectionMetricsMultiple:
    import capo_dynamodb.types.item_collection_metrics

    out: ItemCollectionMetricsMultiple = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dynamodb.types.item_collection_metrics._deserialize_aws_json_1_0(item)
        )
    return out
