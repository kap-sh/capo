"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsCodeBuildProjectLogsConfigS3LogsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean
    import capo_securityhub.types.non_empty_string


class AwsCodeBuildProjectLogsConfigS3LogsDetails(TypedDict, closed=True):
    encryption_disabled: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Whether to disable encryption of the S3 build log output.</p>"""
    location: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN of the S3 bucket and the path prefix for S3 logs.</p>"""
    status: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The current status of the S3 build logs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsCodeBuildProjectLogsConfigS3LogsDetails) -> dict:
    out: dict = {}
    if "encryption_disabled" in value:
        out["EncryptionDisabled"] = value["encryption_disabled"]
    if "location" in value:
        out["Location"] = value["location"]
    if "status" in value:
        out["Status"] = value["status"]
    return out


def _deserialize_json(data: dict) -> AwsCodeBuildProjectLogsConfigS3LogsDetails:
    out: AwsCodeBuildProjectLogsConfigS3LogsDetails = {}  # type: ignore[typeddict-item]
    if data.get("EncryptionDisabled") is not None:
        out["encryption_disabled"] = data["EncryptionDisabled"]
    if data.get("Location") is not None:
        out["location"] = data["Location"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out
