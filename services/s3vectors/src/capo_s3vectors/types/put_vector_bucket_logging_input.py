"""Generated from Smithy shape ``com.amazonaws.s3vectors#PutVectorBucketLoggingInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3vectors.types.vector_bucket_arn
    import capo_s3vectors.types.vector_bucket_logging_status
    import capo_s3vectors.types.vector_bucket_name


class PutVectorBucketLoggingInput(TypedDict, closed=True):
    vector_bucket_name: NotRequired[
        "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
    ]
    """<p>The name of the vector bucket. Specify either <code>vectorBucketName</code> or <code>vectorBucketArn</code>.</p>"""
    vector_bucket_arn: NotRequired[
        "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the vector bucket. Specify either <code>vectorBucketName</code> or <code>vectorBucketArn</code>.</p>"""
    vector_bucket_logging_status: (
        "capo_s3vectors.types.vector_bucket_logging_status.VectorBucketLoggingStatus"
    )
    """<p>The logging status to apply to the vector bucket. To disable logging, specify an empty <code>vectorBucketLoggingStatus</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutVectorBucketLoggingInput) -> dict:
    out: dict = {}
    if "vector_bucket_name" in value:
        out["vectorBucketName"] = value["vector_bucket_name"]
    if "vector_bucket_arn" in value:
        out["vectorBucketArn"] = value["vector_bucket_arn"]
    import capo_s3vectors.types.vector_bucket_logging_status

    out["vectorBucketLoggingStatus"] = (
        capo_s3vectors.types.vector_bucket_logging_status._serialize_json(
            value["vector_bucket_logging_status"]
        )
    )
    return out
