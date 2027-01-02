"""Generated from Smithy shape ``com.amazonaws.dynamodb#SourceTableFeatureDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.global_secondary_indexes
    import capo_dynamodb.types.local_secondary_indexes
    import capo_dynamodb.types.sse_description
    import capo_dynamodb.types.stream_specification
    import capo_dynamodb.types.time_to_live_description
    import capo_dynamodb.types.vector_indexes


class SourceTableFeatureDetails(TypedDict, closed=True):
    local_secondary_indexes: NotRequired[
        "capo_dynamodb.types.local_secondary_indexes.LocalSecondaryIndexes"
    ]
    """<p>Represents the LSI properties for the table when the backup was created. It includes the IndexName, KeySchema and Projection for the LSIs on the table at the time of backup. </p>"""
    global_secondary_indexes: NotRequired[
        "capo_dynamodb.types.global_secondary_indexes.GlobalSecondaryIndexes"
    ]
    """<p>Represents the GSI properties for the table when the backup was created. It includes the IndexName, KeySchema, Projection, and ProvisionedThroughput for the GSIs on the table at the time of backup. </p>"""
    stream_description: NotRequired[
        "capo_dynamodb.types.stream_specification.StreamSpecification"
    ]
    """<p>Stream settings on the table when the backup was created.</p>"""
    time_to_live_description: NotRequired[
        "capo_dynamodb.types.time_to_live_description.TimeToLiveDescription"
    ]
    """<p>Time to Live settings on the table when the backup was created.</p>"""
    sse_description: NotRequired["capo_dynamodb.types.sse_description.SSEDescription"]
    """<p>The description of the server-side encryption status on the table when the backup was created.</p>"""
    vector_indexes: NotRequired["capo_dynamodb.types.vector_indexes.VectorIndexes"]
    """<p>The vector index properties for the table at the time the backup was created, including the index name, vector attribute, dimensions, distance function, search schema, and projection.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SourceTableFeatureDetails:
    out: SourceTableFeatureDetails = {}  # type: ignore[typeddict-item]
    if data.get("LocalSecondaryIndexes") is not None:
        import capo_dynamodb.types.local_secondary_indexes

        out["local_secondary_indexes"] = (
            capo_dynamodb.types.local_secondary_indexes._deserialize_aws_json_1_0(
                data["LocalSecondaryIndexes"]
            )
        )
    if data.get("GlobalSecondaryIndexes") is not None:
        import capo_dynamodb.types.global_secondary_indexes

        out["global_secondary_indexes"] = (
            capo_dynamodb.types.global_secondary_indexes._deserialize_aws_json_1_0(
                data["GlobalSecondaryIndexes"]
            )
        )
    if data.get("StreamDescription") is not None:
        import capo_dynamodb.types.stream_specification

        out["stream_description"] = (
            capo_dynamodb.types.stream_specification._deserialize_aws_json_1_0(
                data["StreamDescription"]
            )
        )
    if data.get("TimeToLiveDescription") is not None:
        import capo_dynamodb.types.time_to_live_description

        out["time_to_live_description"] = (
            capo_dynamodb.types.time_to_live_description._deserialize_aws_json_1_0(
                data["TimeToLiveDescription"]
            )
        )
    if data.get("SSEDescription") is not None:
        import capo_dynamodb.types.sse_description

        out["sse_description"] = (
            capo_dynamodb.types.sse_description._deserialize_aws_json_1_0(
                data["SSEDescription"]
            )
        )
    if data.get("VectorIndexes") is not None:
        import capo_dynamodb.types.vector_indexes

        out["vector_indexes"] = (
            capo_dynamodb.types.vector_indexes._deserialize_aws_json_1_0(
                data["VectorIndexes"]
            )
        )
    return out
