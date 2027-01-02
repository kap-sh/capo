"""Generated from Smithy shape ``com.amazonaws.backup#ReportsInS3Configuration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.account_id
    import capo_backup.types.resource_types
    import capo_backup.types.s3_bucket_name
    import capo_backup.types.s3_key_prefix


class ReportsInS3Configuration(TypedDict, closed=True):
    bucket_name: "capo_backup.types.s3_bucket_name.S3BucketName"
    """<p>The name of the Amazon S3 bucket that receives the reports.</p> <p>The name must be between 3 and 63 characters and can contain only lowercase letters, numbers, periods (.), and hyphens (-).</p>"""
    key_prefix: NotRequired["capo_backup.types.s3_key_prefix.S3KeyPrefix"]
    """<p>The prefix that Backup adds to the object key of each report. If not specified, there is no prefix.</p> <p>The prefix can be up to 200 characters and can contain letters, numbers, and the characters ! - _ . * ' ( ) /.</p>"""
    expected_bucket_owner: "capo_backup.types.account_id.AccountId"
    """<p>The 12-digit account ID of the owner of the Amazon S3 bucket. The account must be your own account or an account in the same organization in Amazon Web Services Organizations. If the bucket is owned by a different account, Backup doesn't deliver the report.</p>"""
    resource_types: "capo_backup.types.resource_types.ResourceTypes"
    """<p>The resource types to deliver file-level error reports for. Specify at least one resource type, and specify each resource type only once. Each resource type must support file-level error reports.</p> <p>To get the resource types available in your account, use the <code>GetSupportedResourceTypes</code> API.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ReportsInS3Configuration) -> dict:
    out: dict = {}
    out["BucketName"] = value["bucket_name"]
    if "key_prefix" in value:
        out["KeyPrefix"] = value["key_prefix"]
    out["ExpectedBucketOwner"] = value["expected_bucket_owner"]
    import capo_backup.types.resource_types

    out["ResourceTypes"] = capo_backup.types.resource_types._serialize_json(
        value["resource_types"]
    )
    return out


def _deserialize_json(data: dict) -> ReportsInS3Configuration:
    out: ReportsInS3Configuration = {}  # type: ignore[typeddict-item]
    if data.get("BucketName") is not None:
        out["bucket_name"] = data["BucketName"]
    else:
        out["bucket_name"] = ""
    if data.get("KeyPrefix") is not None:
        out["key_prefix"] = data["KeyPrefix"]
    if data.get("ExpectedBucketOwner") is not None:
        out["expected_bucket_owner"] = data["ExpectedBucketOwner"]
    else:
        out["expected_bucket_owner"] = ""
    if data.get("ResourceTypes") is not None:
        import capo_backup.types.resource_types

        out["resource_types"] = capo_backup.types.resource_types._deserialize_json(
            data["ResourceTypes"]
        )
    else:
        out["resource_types"] = []
    return out
