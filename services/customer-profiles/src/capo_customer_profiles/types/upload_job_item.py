"""Generated from Smithy shape ``com.amazonaws.customerprofiles#UploadJobItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.expiration_days_integer
    import capo_customer_profiles.types.status_reason
    import capo_customer_profiles.types.string1_to255
    import capo_customer_profiles.types.timestamp
    import capo_customer_profiles.types.upload_job_status
    import capo_customer_profiles.types.uuid


class UploadJobItem(TypedDict, closed=True):
    job_id: NotRequired["capo_customer_profiles.types.uuid.uuid"]
    """<p>The unique identifier of the upload job. </p>"""
    display_name: NotRequired["capo_customer_profiles.types.string1_to255.string1To255"]
    """<p>The name of the upload job. </p>"""
    status: NotRequired[
        "capo_customer_profiles.types.upload_job_status.UploadJobStatus"
    ]
    """<p>The current status of the upload job. </p>"""
    status_reason: NotRequired[
        "capo_customer_profiles.types.status_reason.StatusReason"
    ]
    """<p>The reason for the current status of the upload job. </p>"""
    created_at: NotRequired["capo_customer_profiles.types.timestamp.timestamp"]
    """<p>The timestamp when the upload job was created. </p>"""
    completed_at: NotRequired["capo_customer_profiles.types.timestamp.timestamp"]
    """<p>The timestamp when the upload job was completed. </p>"""
    data_expiry: NotRequired[
        "capo_customer_profiles.types.expiration_days_integer.expirationDaysInteger"
    ]
    """<p>The expiry duration for the profiles ingested with the upload job. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UploadJobItem:
    out: UploadJobItem = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("Status") is not None:
        import capo_customer_profiles.types.upload_job_status

        out["status"] = (
            capo_customer_profiles.types.upload_job_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("StatusReason") is not None:
        import capo_customer_profiles.types.status_reason

        out["status_reason"] = (
            capo_customer_profiles.types.status_reason._deserialize_json(
                data["StatusReason"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["created_at"] = capo_customer_profiles.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("CompletedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["completed_at"] = capo_customer_profiles.types.timestamp._deserialize_json(
            data["CompletedAt"]
        )
    if data.get("DataExpiry") is not None:
        out["data_expiry"] = data["DataExpiry"]
    return out
