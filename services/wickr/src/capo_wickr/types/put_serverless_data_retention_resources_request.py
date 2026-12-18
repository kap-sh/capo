"""Generated from Smithy shape ``com.amazonaws.wickr#PutServerlessDataRetentionResourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string
    import capo_wickr.types.network_id


class PutServerlessDataRetentionResourcesRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network for which to configure serverless data retention resources.</p>"""
    s3_bucket_name: "capo_wickr.types.generic_string.GenericString"
    """<p>The name of the Amazon S3 bucket where retained data is stored.</p>"""
    kms_key_arn: "capo_wickr.types.generic_string.GenericString"
    """<p>The ARN of the Amazon Web Services KMS key used to encrypt retained data.</p>"""
    password_recovery_kms_key_arn: NotRequired[
        "capo_wickr.types.generic_string.GenericString"
    ]
    """<p>The optional ARN of the Amazon Web Services KMS key used for password recovery of serverless data retention resources.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutServerlessDataRetentionResourcesRequest) -> dict:
    out: dict = {}
    out["s3BucketName"] = value["s3_bucket_name"]
    out["kmsKeyArn"] = value["kms_key_arn"]
    if "password_recovery_kms_key_arn" in value:
        out["passwordRecoveryKmsKeyArn"] = value["password_recovery_kms_key_arn"]
    return out


def deserialize_json(data: dict) -> PutServerlessDataRetentionResourcesRequest:
    out: PutServerlessDataRetentionResourcesRequest = {}  # type: ignore[typeddict-item]
    if data.get("networkId") is not None:
        out["network_id"] = data["networkId"]
    else:
        out["network_id"] = ""
    if data.get("s3BucketName") is not None:
        out["s3_bucket_name"] = data["s3BucketName"]
    else:
        out["s3_bucket_name"] = ""
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    else:
        out["kms_key_arn"] = ""
    if data.get("passwordRecoveryKmsKeyArn") is not None:
        out["password_recovery_kms_key_arn"] = data["passwordRecoveryKmsKeyArn"]
    return out
