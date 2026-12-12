"""Generated from Smithy shape ``com.amazonaws.s3vectors#GetVectorBucketLoggingOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3vectors.errors import DeserializationError

if TYPE_CHECKING:
    import capo_s3vectors.types.vector_bucket_logging_status


class GetVectorBucketLoggingOutput(TypedDict, closed=True):
    vector_bucket_logging_status: (
        "capo_s3vectors.types.vector_bucket_logging_status.VectorBucketLoggingStatus"
    )
    """<p>The logging status of the vector bucket. If logging is disabled, <code>loggingEnabled</code> is absent.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetVectorBucketLoggingOutput) -> dict:
    out: dict = {}
    import capo_s3vectors.types.vector_bucket_logging_status

    out["vectorBucketLoggingStatus"] = (
        capo_s3vectors.types.vector_bucket_logging_status.serialize_json(
            value["vector_bucket_logging_status"]
        )
    )
    return out


def deserialize_json(data: dict) -> GetVectorBucketLoggingOutput:
    out: GetVectorBucketLoggingOutput = {}  # type: ignore[typeddict-item]
    if data.get("vectorBucketLoggingStatus") is not None:
        import capo_s3vectors.types.vector_bucket_logging_status

        out["vector_bucket_logging_status"] = (
            capo_s3vectors.types.vector_bucket_logging_status.deserialize_json(
                data["vectorBucketLoggingStatus"]
            )
        )
    else:
        raise DeserializationError(
            "GetVectorBucketLoggingOutput.vector_bucket_logging_status required"
        )
    return out
