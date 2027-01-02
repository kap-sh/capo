"""Generated from Smithy shape ``com.amazonaws.s3vectors#GetVectorBucketOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3vectors.errors import DeserializationError

if TYPE_CHECKING:
    import capo_s3vectors.types.vector_bucket


class GetVectorBucketOutput(TypedDict, closed=True):
    vector_bucket: "capo_s3vectors.types.vector_bucket.VectorBucket"
    """<p>The attributes of the vector bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetVectorBucketOutput:
    out: GetVectorBucketOutput = {}  # type: ignore[typeddict-item]
    if data.get("vectorBucket") is not None:
        import capo_s3vectors.types.vector_bucket

        out["vector_bucket"] = capo_s3vectors.types.vector_bucket._deserialize_json(
            data["vectorBucket"]
        )
    else:
        raise DeserializationError("GetVectorBucketOutput.vector_bucket required")
    return out
