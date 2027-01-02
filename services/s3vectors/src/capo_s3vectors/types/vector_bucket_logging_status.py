"""Generated from Smithy shape ``com.amazonaws.s3vectors#VectorBucketLoggingStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3vectors.types.logging_enabled


class VectorBucketLoggingStatus(TypedDict, closed=True):
    logging_enabled: NotRequired["capo_s3vectors.types.logging_enabled.LoggingEnabled"]
    """<p>Where logs for the vector bucket are delivered and how the log objects are named. Must be populated to enable logging.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VectorBucketLoggingStatus) -> dict:
    out: dict = {}
    if "logging_enabled" in value:
        import capo_s3vectors.types.logging_enabled

        out["loggingEnabled"] = capo_s3vectors.types.logging_enabled._serialize_json(
            value["logging_enabled"]
        )
    return out


def _deserialize_json(data: dict) -> VectorBucketLoggingStatus:
    out: VectorBucketLoggingStatus = {}  # type: ignore[typeddict-item]
    if data.get("loggingEnabled") is not None:
        import capo_s3vectors.types.logging_enabled

        out["logging_enabled"] = capo_s3vectors.types.logging_enabled._deserialize_json(
            data["loggingEnabled"]
        )
    return out
