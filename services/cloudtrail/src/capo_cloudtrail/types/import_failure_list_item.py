"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ImportFailureListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.date
    import capo_cloudtrail.types.import_failure_status
    import capo_cloudtrail.types.string


class ImportFailureListItem(TypedDict, closed=True):
    location: NotRequired["capo_cloudtrail.types.string.String"]
    """<p> The location of the failure in the S3 bucket. </p>"""
    status: NotRequired[
        "capo_cloudtrail.types.import_failure_status.ImportFailureStatus"
    ]
    """<p> The status of the import. </p>"""
    error_type: NotRequired["capo_cloudtrail.types.string.String"]
    """<p> The type of import error. </p>"""
    error_message: NotRequired["capo_cloudtrail.types.string.String"]
    """<p> Provides the reason the import failed. </p>"""
    last_updated_time: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p> When the import was last updated. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImportFailureListItem:
    out: ImportFailureListItem = {}  # type: ignore[typeddict-item]
    if data.get("Location") is not None:
        out["location"] = data["Location"]
    if data.get("Status") is not None:
        import capo_cloudtrail.types.import_failure_status

        out["status"] = (
            capo_cloudtrail.types.import_failure_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("ErrorType") is not None:
        out["error_type"] = data["ErrorType"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("LastUpdatedTime") is not None:
        import capo_cloudtrail.types.date

        out["last_updated_time"] = capo_cloudtrail.types.date._deserialize_aws_json_1_1(
            data["LastUpdatedTime"]
        )
    return out
