"""Generated from Smithy shape ``com.amazonaws.s3vectors#LoggingEnabled``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3vectors.errors import DeserializationError

if TYPE_CHECKING:
    import capo_s3vectors.types.logging_target_bucket
    import capo_s3vectors.types.logging_target_prefix
    import capo_s3vectors.types.target_object_key_format


class LoggingEnabled(TypedDict, closed=True):
    target_bucket: "capo_s3vectors.types.logging_target_bucket.LoggingTargetBucket"
    """<p>The name of the general purpose bucket that logs are delivered to. The bucket must be in the same Amazon Web Services Region and owned by the same Amazon Web Services account as the vector bucket. The bucket can't use SSE-KMS or DSSE-KMS default encryption and can't have S3 Object Lock enabled.</p> <p>The bucket also can't have Requester Pays enabled. S3 Vectors doesn't check for Requester Pays when you enable or update logging. If the target bucket has Requester Pays enabled, log records can't be delivered and are lost.</p> <p>You can deliver logs from multiple vector buckets to the same target bucket. In this case, choose a different <code>targetPrefix</code> for each vector bucket so that you can tell their log objects apart.</p>"""
    target_prefix: "capo_s3vectors.types.logging_target_prefix.LoggingTargetPrefix"
    """<p>The prefix for the keys of the log objects that are delivered to the target bucket. Specify an empty string if you don't want to add a prefix. The prefix can be up to 800 bytes in UTF-8 encoding.</p>"""
    target_object_key_format: (
        "capo_s3vectors.types.target_object_key_format.TargetObjectKeyFormat"
    )
    """<p>The key format of the log objects. Log object keys are always partitioned by date.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LoggingEnabled) -> dict:
    out: dict = {}
    out["targetBucket"] = value["target_bucket"]
    out["targetPrefix"] = value["target_prefix"]
    import capo_s3vectors.types.target_object_key_format

    out["targetObjectKeyFormat"] = (
        capo_s3vectors.types.target_object_key_format._serialize_json(
            value["target_object_key_format"]
        )
    )
    return out


def _deserialize_json(data: dict) -> LoggingEnabled:
    out: LoggingEnabled = {}  # type: ignore[typeddict-item]
    if data.get("targetBucket") is not None:
        out["target_bucket"] = data["targetBucket"]
    else:
        out["target_bucket"] = ""
    if data.get("targetPrefix") is not None:
        out["target_prefix"] = data["targetPrefix"]
    else:
        out["target_prefix"] = ""
    if data.get("targetObjectKeyFormat") is not None:
        import capo_s3vectors.types.target_object_key_format

        out["target_object_key_format"] = (
            capo_s3vectors.types.target_object_key_format._deserialize_json(
                data["targetObjectKeyFormat"]
            )
        )
    else:
        raise DeserializationError("LoggingEnabled.target_object_key_format required")
    return out
