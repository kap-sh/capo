"""Generated from Smithy shape ``com.amazonaws.s3vectors#CreateVectorBucketInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3vectors.types.encryption_configuration
    import capo_s3vectors.types.tags_map
    import capo_s3vectors.types.vector_bucket_name


class CreateVectorBucketInput(TypedDict, closed=True):
    vector_bucket_name: "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
    """<p>The name of the vector bucket to create. </p>"""
    encryption_configuration: NotRequired[
        "capo_s3vectors.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The encryption configuration for the vector bucket. By default, if you don't specify, all new vectors in Amazon S3 vector buckets use server-side encryption with Amazon S3 managed keys (SSE-S3), specifically <code>AES256</code>. </p>"""
    tags: NotRequired["capo_s3vectors.types.tags_map.TagsMap"]
    """<p>An array of user-defined tags that you would like to apply to the vector bucket that you are creating. A tag is a key-value pair that you apply to your resources. Tags can help you organize and control access to resources. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html">Tagging for cost allocation or attribute-based access control (ABAC)</a>.</p> <note> <p>You must have the <code>s3vectors:TagResource</code> permission in addition to <code>s3vectors:CreateVectorBucket</code> permission to create a vector bucket with tags.</p> </note>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateVectorBucketInput) -> dict:
    out: dict = {}
    out["vectorBucketName"] = value["vector_bucket_name"]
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
