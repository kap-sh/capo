"""Generated from Smithy shape ``com.amazonaws.datasync#S3ManifestConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.iam_role_arn
    import capo_datasync.types.s3_bucket_arn
    import capo_datasync.types.s3_object_version_id
    import capo_datasync.types.s3_subdirectory


class S3ManifestConfig(TypedDict, closed=True):
    manifest_object_path: "capo_datasync.types.s3_subdirectory.S3Subdirectory"
    """<p>Specifies the Amazon S3 object key of your manifest. This can include a prefix (for example, <code>prefix/my-manifest.csv</code>).</p>"""
    bucket_access_role_arn: "capo_datasync.types.iam_role_arn.IamRoleArn"
    """<p>Specifies the Identity and Access Management (IAM) role that allows DataSync to access your manifest. For more information, see <a href="https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html#transferring-with-manifest-access">Providing DataSync access to your manifest</a>.</p>"""
    s3_bucket_arn: "capo_datasync.types.s3_bucket_arn.S3BucketArn"
    """<p>Specifies the Amazon Resource Name (ARN) of the S3 bucket where you're hosting your manifest.</p>"""
    manifest_object_version_id: NotRequired[
        "capo_datasync.types.s3_object_version_id.S3ObjectVersionId"
    ]
    """<p>Specifies the object version ID of the manifest that you want DataSync to use. If you don't set this, DataSync uses the latest version of the object.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3ManifestConfig) -> dict:
    out: dict = {}
    out["ManifestObjectPath"] = value["manifest_object_path"]
    out["BucketAccessRoleArn"] = value["bucket_access_role_arn"]
    out["S3BucketArn"] = value["s3_bucket_arn"]
    if "manifest_object_version_id" in value:
        out["ManifestObjectVersionId"] = value["manifest_object_version_id"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> S3ManifestConfig:
    out: S3ManifestConfig = {}  # type: ignore[typeddict-item]
    if data.get("ManifestObjectPath") is not None:
        out["manifest_object_path"] = data["ManifestObjectPath"]
    else:
        out["manifest_object_path"] = ""
    if data.get("BucketAccessRoleArn") is not None:
        out["bucket_access_role_arn"] = data["BucketAccessRoleArn"]
    else:
        out["bucket_access_role_arn"] = ""
    if data.get("S3BucketArn") is not None:
        out["s3_bucket_arn"] = data["S3BucketArn"]
    else:
        out["s3_bucket_arn"] = ""
    if data.get("ManifestObjectVersionId") is not None:
        out["manifest_object_version_id"] = data["ManifestObjectVersionId"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: S3ManifestConfig) -> dict:
    out: dict = {}
    out["ManifestObjectPath"] = value["manifest_object_path"]
    out["BucketAccessRoleArn"] = value["bucket_access_role_arn"]
    out["S3BucketArn"] = value["s3_bucket_arn"]
    if "manifest_object_version_id" in value:
        out["ManifestObjectVersionId"] = value["manifest_object_version_id"]
    return out


def _deserialize_cbor(data: dict) -> S3ManifestConfig:
    out: S3ManifestConfig = {}  # type: ignore[typeddict-item]
    if data.get("ManifestObjectPath") is not None:
        out["manifest_object_path"] = data["ManifestObjectPath"]
    else:
        out["manifest_object_path"] = ""
    if data.get("BucketAccessRoleArn") is not None:
        out["bucket_access_role_arn"] = data["BucketAccessRoleArn"]
    else:
        out["bucket_access_role_arn"] = ""
    if data.get("S3BucketArn") is not None:
        out["s3_bucket_arn"] = data["S3BucketArn"]
    else:
        out["s3_bucket_arn"] = ""
    if data.get("ManifestObjectVersionId") is not None:
        out["manifest_object_version_id"] = data["ManifestObjectVersionId"]
    return out
