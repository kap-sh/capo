"""Generated from Smithy shape ``com.amazonaws.s3vectors#CreateIndexInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3vectors.types.data_type
    import capo_s3vectors.types.dimension
    import capo_s3vectors.types.distance_metric
    import capo_s3vectors.types.encryption_configuration
    import capo_s3vectors.types.index_name
    import capo_s3vectors.types.metadata_configuration
    import capo_s3vectors.types.tags_map
    import capo_s3vectors.types.vector_bucket_arn
    import capo_s3vectors.types.vector_bucket_name


class CreateIndexInput(TypedDict, closed=True):
    vector_bucket_name: NotRequired[
        "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
    ]
    """<p>The name of the vector bucket to create the vector index in. </p>"""
    vector_bucket_arn: NotRequired[
        "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the vector bucket to create the vector index in.</p>"""
    index_name: "capo_s3vectors.types.index_name.IndexName"
    """<p>The name of the vector index to create. </p>"""
    data_type: "capo_s3vectors.types.data_type.DataType"
    """<p>The data type of the vectors to be inserted into the vector index. </p>"""
    dimension: "capo_s3vectors.types.dimension.Dimension"
    """<p>The dimensions of the vectors to be inserted into the vector index. </p>"""
    distance_metric: "capo_s3vectors.types.distance_metric.DistanceMetric"
    """<p>The distance metric to be used for similarity search. </p>"""
    metadata_configuration: NotRequired[
        "capo_s3vectors.types.metadata_configuration.MetadataConfiguration"
    ]
    """<p>The metadata configuration for the vector index. </p>"""
    encryption_configuration: NotRequired[
        "capo_s3vectors.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The encryption configuration for a vector index. By default, if you don't specify, all new vectors in the vector index will use the encryption configuration of the vector bucket.</p>"""
    tags: NotRequired["capo_s3vectors.types.tags_map.TagsMap"]
    """<p>An array of user-defined tags that you would like to apply to the vector index that you are creating. A tag is a key-value pair that you apply to your resources. Tags can help you organize, track costs, and control access to resources. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html">Tagging for cost allocation or attribute-based access control (ABAC)</a>.</p> <note> <p>You must have the <code>s3vectors:TagResource</code> permission in addition to <code>s3vectors:CreateIndex</code> permission to create a vector index with tags.</p> </note>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateIndexInput) -> dict:
    out: dict = {}
    if "vector_bucket_name" in value:
        out["vectorBucketName"] = value["vector_bucket_name"]
    if "vector_bucket_arn" in value:
        out["vectorBucketArn"] = value["vector_bucket_arn"]
    out["indexName"] = value["index_name"]
    import capo_s3vectors.types.data_type

    out["dataType"] = capo_s3vectors.types.data_type._serialize_json(value["data_type"])
    out["dimension"] = value["dimension"]
    import capo_s3vectors.types.distance_metric

    out["distanceMetric"] = capo_s3vectors.types.distance_metric._serialize_json(
        value["distance_metric"]
    )
    if "metadata_configuration" in value:
        import capo_s3vectors.types.metadata_configuration

        out["metadataConfiguration"] = (
            capo_s3vectors.types.metadata_configuration._serialize_json(
                value["metadata_configuration"]
            )
        )
    if "encryption_configuration" in value:
        import capo_s3vectors.types.encryption_configuration

        out["encryptionConfiguration"] = (
            capo_s3vectors.types.encryption_configuration._serialize_json(
                value["encryption_configuration"]
            )
        )
    if "tags" in value:
        import capo_s3vectors.types.tags_map

        out["tags"] = capo_s3vectors.types.tags_map._serialize_json(value["tags"])
    return out
