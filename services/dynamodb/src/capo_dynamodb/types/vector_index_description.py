"""Generated from Smithy shape ``com.amazonaws.dynamodb#VectorIndexDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.backfilling
    import capo_dynamodb.types.index_name
    import capo_dynamodb.types.index_status
    import capo_dynamodb.types.long_object
    import capo_dynamodb.types.positive_long_object
    import capo_dynamodb.types.projection
    import capo_dynamodb.types.search_schema
    import capo_dynamodb.types.string
    import capo_dynamodb.types.vector_attribute_definition
    import capo_dynamodb.types.vector_distance_function


class VectorIndexDescription(TypedDict, closed=True):
    index_name: NotRequired["capo_dynamodb.types.index_name.IndexName"]
    """<p>The name of the vector index.</p>"""
    search_schema: NotRequired["capo_dynamodb.types.search_schema.SearchSchema"]
    """<p>The search schema that defines partition key and inline filter attributes for the vector index.</p>"""
    projection: NotRequired["capo_dynamodb.types.projection.Projection"]
    """<p>Specifies attributes that are copied (projected) from the table into the vector index.</p>"""
    vector_attribute: NotRequired[
        "capo_dynamodb.types.vector_attribute_definition.VectorAttributeDefinition"
    ]
    """<p>The vector attribute configuration for the index.</p>"""
    dimensions: NotRequired[
        "capo_dynamodb.types.positive_long_object.PositiveLongObject"
    ]
    """<p>The number of dimensions in each vector.</p>"""
    distance_function: NotRequired[
        "capo_dynamodb.types.vector_distance_function.VectorDistanceFunction"
    ]
    """<p>The distance function used to calculate similarity between vectors.</p>"""
    index_status: NotRequired["capo_dynamodb.types.index_status.IndexStatus"]
    """<p>The current state of the vector index:</p> <ul> <li> <p> <code>CREATING</code> - The index is being created.</p> </li> <li> <p> <code>ACTIVE</code> - The index is ready for use.</p> </li> <li> <p> <code>DELETING</code> - The index is being deleted.</p> </li> </ul>"""
    backfilling: NotRequired["capo_dynamodb.types.backfilling.Backfilling"]
    """<p>Specifies whether the index is currently backfilling. During backfill, <code>SearchVectors</code> operations might return incomplete results.</p>"""
    index_size_bytes: NotRequired["capo_dynamodb.types.long_object.LongObject"]
    """<p>The total size of the vector index, in bytes. Amazon DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value.</p>"""
    item_count: NotRequired["capo_dynamodb.types.long_object.LongObject"]
    """<p>The number of items indexed in the vector index. Amazon DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value.</p>"""
    index_arn: NotRequired["capo_dynamodb.types.string.String"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the vector index.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> VectorIndexDescription:
    out: VectorIndexDescription = {}  # type: ignore[typeddict-item]
    if data.get("IndexName") is not None:
        out["index_name"] = data["IndexName"]
    if data.get("SearchSchema") is not None:
        import capo_dynamodb.types.search_schema

        out["search_schema"] = (
            capo_dynamodb.types.search_schema._deserialize_aws_json_1_0(
                data["SearchSchema"]
            )
        )
    if data.get("Projection") is not None:
        import capo_dynamodb.types.projection

        out["projection"] = capo_dynamodb.types.projection._deserialize_aws_json_1_0(
            data["Projection"]
        )
    if data.get("VectorAttribute") is not None:
        import capo_dynamodb.types.vector_attribute_definition

        out["vector_attribute"] = (
            capo_dynamodb.types.vector_attribute_definition._deserialize_aws_json_1_0(
                data["VectorAttribute"]
            )
        )
    if data.get("Dimensions") is not None:
        out["dimensions"] = data["Dimensions"]
    if data.get("DistanceFunction") is not None:
        import capo_dynamodb.types.vector_distance_function

        out["distance_function"] = (
            capo_dynamodb.types.vector_distance_function._deserialize_aws_json_1_0(
                data["DistanceFunction"]
            )
        )
    if data.get("IndexStatus") is not None:
        import capo_dynamodb.types.index_status

        out["index_status"] = (
            capo_dynamodb.types.index_status._deserialize_aws_json_1_0(
                data["IndexStatus"]
            )
        )
    if data.get("Backfilling") is not None:
        out["backfilling"] = data["Backfilling"]
    if data.get("IndexSizeBytes") is not None:
        out["index_size_bytes"] = data["IndexSizeBytes"]
    if data.get("ItemCount") is not None:
        out["item_count"] = data["ItemCount"]
    if data.get("IndexArn") is not None:
        out["index_arn"] = data["IndexArn"]
    return out
