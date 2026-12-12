"""Generated from Smithy shape ``com.amazonaws.s3vectors#GetVectorBucketLoggingInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3vectors.types.vector_bucket_arn
    import capo_s3vectors.types.vector_bucket_name


class GetVectorBucketLoggingInput(TypedDict, closed=True):
    vector_bucket_name: NotRequired[
        "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
    ]
    """<p>The name of the vector bucket. Specify either <code>vectorBucketName</code> or <code>vectorBucketArn</code>.</p>"""
    vector_bucket_arn: NotRequired[
        "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the vector bucket. Specify either <code>vectorBucketName</code> or <code>vectorBucketArn</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetVectorBucketLoggingInput) -> dict:
    out: dict = {}
    if "vector_bucket_name" in value:
        out["vectorBucketName"] = value["vector_bucket_name"]
    if "vector_bucket_arn" in value:
        out["vectorBucketArn"] = value["vector_bucket_arn"]
    return out


def deserialize_json(data: dict) -> GetVectorBucketLoggingInput:
    out: GetVectorBucketLoggingInput = {}  # type: ignore[typeddict-item]
    if data.get("vectorBucketName") is not None:
        out["vector_bucket_name"] = data["vectorBucketName"]
    if data.get("vectorBucketArn") is not None:
        out["vector_bucket_arn"] = data["vectorBucketArn"]
    return out
