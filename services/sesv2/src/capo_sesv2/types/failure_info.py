"""Generated from Smithy shape ``com.amazonaws.sesv2#FailureInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.error_message
    import capo_sesv2.types.failed_records_s3_url


class FailureInfo(TypedDict, closed=True):
    failed_records_s3_url: NotRequired[
        "capo_sesv2.types.failed_records_s3_url.FailedRecordsS3Url"
    ]
    """<p>An Amazon S3 pre-signed URL that contains all the failed records and related information.</p>"""
    error_message: NotRequired["capo_sesv2.types.error_message.ErrorMessage"]
    """<p>A message about why the job failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FailureInfo:
    out: FailureInfo = {}  # type: ignore[typeddict-item]
    if data.get("FailedRecordsS3Url") is not None:
        out["failed_records_s3_url"] = data["FailedRecordsS3Url"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
