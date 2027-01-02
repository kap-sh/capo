"""Generated from Smithy shape ``com.amazonaws.s3vectors#CreateVectorBucketOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3vectors.types.vector_bucket_arn


class CreateVectorBucketOutput(TypedDict, closed=True):
    vector_bucket_arn: NotRequired[
        "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the newly created vector bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateVectorBucketOutput:
    out: CreateVectorBucketOutput = {}  # type: ignore[typeddict-item]
    if data.get("vectorBucketArn") is not None:
        out["vector_bucket_arn"] = data["vectorBucketArn"]
    return out
