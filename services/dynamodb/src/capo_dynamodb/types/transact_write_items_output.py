"""Generated from Smithy shape ``com.amazonaws.dynamodb#TransactWriteItemsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.consumed_capacity_multiple
    import capo_dynamodb.types.item_collection_metrics_per_table


class TransactWriteItemsOutput(TypedDict, closed=True):
    consumed_capacity: NotRequired[
        "capo_dynamodb.types.consumed_capacity_multiple.ConsumedCapacityMultiple"
    ]
    """<p>The capacity units consumed by the entire <code>TransactWriteItems</code> operation. The values of the list are ordered according to the ordering of the <code>TransactItems</code> request parameter. </p> <p>If the table has vector indexes, each element also includes a <code>VectorIndexes</code> field with <code>VectorWriteRequestBytes</code> consumed for each affected vector index.</p>"""
    item_collection_metrics: NotRequired[
        "capo_dynamodb.types.item_collection_metrics_per_table.ItemCollectionMetricsPerTable"
    ]
    """<p>A list of tables that were processed by <code>TransactWriteItems</code> and, for each table, information about any item collections that were affected by individual <code>UpdateItem</code>, <code>PutItem</code>, or <code>DeleteItem</code> operations. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> TransactWriteItemsOutput:
    out: TransactWriteItemsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ConsumedCapacity") is not None:
        import capo_dynamodb.types.consumed_capacity_multiple

        out["consumed_capacity"] = (
            capo_dynamodb.types.consumed_capacity_multiple._deserialize_aws_json_1_0(
                data["ConsumedCapacity"]
            )
        )
    if data.get("ItemCollectionMetrics") is not None:
        import capo_dynamodb.types.item_collection_metrics_per_table

        out["item_collection_metrics"] = (
            capo_dynamodb.types.item_collection_metrics_per_table._deserialize_aws_json_1_0(
                data["ItemCollectionMetrics"]
            )
        )
    return out
