"""Generated from Smithy shape ``com.amazonaws.deadline#RegionalJobAttachmentSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.aws_region
    import capo_deadline.types.s3_bucket_name
    import capo_deadline.types.s3_prefix


class RegionalJobAttachmentSetting(TypedDict, closed=True):
    region: "capo_deadline.types.aws_region.AwsRegion"
    """The Amazon Web Services Region (for example, <code>us-west-2</code>) that these job attachments storage settings apply to."""
    s3_bucket_name: "capo_deadline.types.s3_bucket_name.S3BucketName"
    """The Amazon S3 bucket name for job attachments storage in this Region."""
    root_prefix: "capo_deadline.types.s3_prefix.S3Prefix"
    """The root prefix for job attachments storage in this Region."""


# --- restJson1 ser/de ---
def _serialize_json(value: RegionalJobAttachmentSetting) -> dict:
    out: dict = {}
    out["region"] = value["region"]
    out["s3BucketName"] = value["s3_bucket_name"]
    out["rootPrefix"] = value["root_prefix"]
    return out


def _deserialize_json(data: dict) -> RegionalJobAttachmentSetting:
    out: RegionalJobAttachmentSetting = {}  # type: ignore[typeddict-item]
    if data.get("region") is not None:
        out["region"] = data["region"]
    else:
        out["region"] = ""
    if data.get("s3BucketName") is not None:
        out["s3_bucket_name"] = data["s3BucketName"]
    else:
        out["s3_bucket_name"] = ""
    if data.get("rootPrefix") is not None:
        out["root_prefix"] = data["rootPrefix"]
    else:
        out["root_prefix"] = ""
    return out
