"""Generated from Smithy shape ``com.amazonaws.wickr#GetServerlessDataRetentionResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string


class GetServerlessDataRetentionResourcesResponse(TypedDict, closed=True):
    s3_bucket_name: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The name of the Amazon S3 bucket where retained data is stored.</p>"""
    kms_key_arn: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The ARN of the Amazon Web Services KMS key used to encrypt retained data.</p>"""
    password_recovery_kms_key_arn: NotRequired[
        "capo_wickr.types.generic_string.GenericString"
    ]
    """<p>The ARN of the Amazon Web Services KMS key used for password recovery.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetServerlessDataRetentionResourcesResponse) -> dict:
    out: dict = {}
    if "s3_bucket_name" in value:
        out["s3BucketName"] = value["s3_bucket_name"]
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    if "password_recovery_kms_key_arn" in value:
        out["passwordRecoveryKmsKeyArn"] = value["password_recovery_kms_key_arn"]
    return out


def deserialize_json(data: dict) -> GetServerlessDataRetentionResourcesResponse:
    out: GetServerlessDataRetentionResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("s3BucketName") is not None:
        out["s3_bucket_name"] = data["s3BucketName"]
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    if data.get("passwordRecoveryKmsKeyArn") is not None:
        out["password_recovery_kms_key_arn"] = data["passwordRecoveryKmsKeyArn"]
    return out
