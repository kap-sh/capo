"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsS3BucketLoggingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsS3BucketLoggingConfiguration(TypedDict, closed=True):
    destination_bucket_name: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of the S3 bucket where log files for the S3 bucket are stored.</p>"""
    log_file_prefix: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The prefix added to log files for the S3 bucket.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsS3BucketLoggingConfiguration) -> dict:
    out: dict = {}
    if "destination_bucket_name" in value:
        out["DestinationBucketName"] = value["destination_bucket_name"]
    if "log_file_prefix" in value:
        out["LogFilePrefix"] = value["log_file_prefix"]
    return out


def _deserialize_json(data: dict) -> AwsS3BucketLoggingConfiguration:
    out: AwsS3BucketLoggingConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("DestinationBucketName") is not None:
        out["destination_bucket_name"] = data["DestinationBucketName"]
    if data.get("LogFilePrefix") is not None:
        out["log_file_prefix"] = data["LogFilePrefix"]
    return out
