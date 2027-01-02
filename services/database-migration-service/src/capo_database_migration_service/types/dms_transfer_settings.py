"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DmsTransferSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string


class DmsTransferSettings(TypedDict, closed=True):
    service_access_role_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) used by the service access IAM role. The role must allow the <code>iam:PassRole</code> action.</p>"""
    bucket_name: NotRequired["capo_database_migration_service.types.string.String"]
    """<p> The name of the S3 bucket to use. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DmsTransferSettings) -> dict:
    out: dict = {}
    if "service_access_role_arn" in value:
        out["ServiceAccessRoleArn"] = value["service_access_role_arn"]
    if "bucket_name" in value:
        out["BucketName"] = value["bucket_name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> DmsTransferSettings:
    out: DmsTransferSettings = {}  # type: ignore[typeddict-item]
    if data.get("ServiceAccessRoleArn") is not None:
        out["service_access_role_arn"] = data["ServiceAccessRoleArn"]
    if data.get("BucketName") is not None:
        out["bucket_name"] = data["BucketName"]
    return out
