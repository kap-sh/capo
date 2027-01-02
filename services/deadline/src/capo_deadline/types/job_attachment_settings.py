"""Generated from Smithy shape ``com.amazonaws.deadline#JobAttachmentSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.multi_region_job_attachment_settings
    import capo_deadline.types.s3_bucket_name
    import capo_deadline.types.s3_prefix


class JobAttachmentSettings(TypedDict, closed=True):
    s3_bucket_name: "capo_deadline.types.s3_bucket_name.S3BucketName"
    """The Amazon S3 bucket name."""
    root_prefix: "capo_deadline.types.s3_prefix.S3Prefix"
    """The root prefix."""
    multi_region_settings: NotRequired[
        "capo_deadline.types.multi_region_job_attachment_settings.MultiRegionJobAttachmentSettings"
    ]
    """The job attachment storage for additional Amazon Web Services Regions when the queue is associated with a multi-Region fleet. Workers in each additional Region read job attachments data from the bucket configured for that Region instead of accessing the home Region's bucket. If not provided, the queue has no additional-Region job attachment storage and can't be associated with a multi-Region fleet."""


# --- restJson1 ser/de ---
def _serialize_json(value: JobAttachmentSettings) -> dict:
    out: dict = {}
    out["s3BucketName"] = value["s3_bucket_name"]
    out["rootPrefix"] = value["root_prefix"]
    if "multi_region_settings" in value:
        import capo_deadline.types.multi_region_job_attachment_settings

        out["multiRegionSettings"] = (
            capo_deadline.types.multi_region_job_attachment_settings._serialize_json(
                value["multi_region_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> JobAttachmentSettings:
    out: JobAttachmentSettings = {}  # type: ignore[typeddict-item]
    if data.get("s3BucketName") is not None:
        out["s3_bucket_name"] = data["s3BucketName"]
    else:
        out["s3_bucket_name"] = ""
    if data.get("rootPrefix") is not None:
        out["root_prefix"] = data["rootPrefix"]
    else:
        out["root_prefix"] = ""
    if data.get("multiRegionSettings") is not None:
        import capo_deadline.types.multi_region_job_attachment_settings

        out["multi_region_settings"] = (
            capo_deadline.types.multi_region_job_attachment_settings._deserialize_json(
                data["multiRegionSettings"]
            )
        )
    return out
