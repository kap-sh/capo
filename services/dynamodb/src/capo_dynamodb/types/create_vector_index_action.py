"""Generated from Smithy shape ``com.amazonaws.dynamodb#CreateVectorIndexAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.index_name
    import capo_dynamodb.types.positive_long_object
    import capo_dynamodb.types.projection
    import capo_dynamodb.types.search_schema
    import capo_dynamodb.types.vector_attribute_definition
    import capo_dynamodb.types.vector_distance_function


class CreateVectorIndexAction(TypedDict, closed=True):
    index_name: "capo_dynamodb.types.index_name.IndexName"
    """<p>The name of the vector index. Must be unique within the table.</p>"""
    vector_attribute: (
        "capo_dynamodb.types.vector_attribute_definition.VectorAttributeDefinition"
    )
    """<p>The attribute that contains vector embeddings. If multiple vector indexes reference the same attribute, they must all use the same number of dimensions.</p>"""
    search_schema: NotRequired["capo_dynamodb.types.search_schema.SearchSchema"]
    """<p>The partition key and inline filter attribute definitions for the vector index.</p>"""
    projection: "capo_dynamodb.types.projection.Projection"
    """<p>Specifies attributes that are copied (projected) from the table into the vector index.</p>"""
    dimensions: "capo_dynamodb.types.positive_long_object.PositiveLongObject"
    """<p>The number of dimensions in each vector.</p>"""
    distance_function: (
        "capo_dynamodb.types.vector_distance_function.VectorDistanceFunction"
    )
    """<p>The distance function used to calculate similarity. Valid values: <code>COSINE</code>, <code>EUCLIDEAN</code>, <code>DOT_PRODUCT</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateVectorIndexAction) -> dict:
    out: dict = {}
    out["IndexName"] = value["index_name"]
    import capo_dynamodb.types.vector_attribute_definition

    out["VectorAttribute"] = (
        capo_dynamodb.types.vector_attribute_definition._serialize_aws_json_1_0(
            value["vector_attribute"]
        )
    )
    if "search_schema" in value:
        import capo_dynamodb.types.search_schema

        out["SearchSchema"] = capo_dynamodb.types.search_schema._serialize_aws_json_1_0(
            value["search_schema"]
        )
    import capo_dynamodb.types.projection

    out["Projection"] = capo_dynamodb.types.projection._serialize_aws_json_1_0(
        value["projection"]
    )
    out["Dimensions"] = value["dimensions"]
    import capo_dynamodb.types.vector_distance_function

    out["DistanceFunction"] = (
        capo_dynamodb.types.vector_distance_function._serialize_aws_json_1_0(
            value["distance_function"]
        )
    )
    return out
