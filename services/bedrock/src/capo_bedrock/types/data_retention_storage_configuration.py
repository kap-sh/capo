"""Generated from Smithy shape ``com.amazonaws.bedrock#DataRetentionStorageConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.account_id
    import capo_bedrock.types.data_retention_storage_bucket_arn
    import capo_bedrock.types.kms_key_arn


class DataRetentionStorageConfiguration(TypedDict, closed=True):
    kms_key_arn: "capo_bedrock.types.kms_key_arn.KmsKeyArn"
    """<p>The Amazon Resource Name (ARN) of the customer managed AWS Key Management Service (AWS KMS) key you use to encrypt retained data. Specify an enabled symmetric encryption key in the AWS Region where you register the configuration. You cannot specify a key alias.</p>"""
    s3_bucket_arn: "capo_bedrock.types.data_retention_storage_bucket_arn.DataRetentionStorageBucketArn"
    """<p>The Amazon Resource Name (ARN) of the Amazon S3 bucket that receives retained data. The bucket must be in the AWS Region where you register the configuration.</p>"""
    s3_bucket_owner: "capo_bedrock.types.account_id.AccountId"
    """<p>The AWS account ID of the destination bucket's owner. You must specify the owner, even when the bucket belongs to another account. Amazon Bedrock uses this ID to verify bucket ownership for each delivery request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DataRetentionStorageConfiguration) -> dict:
    out: dict = {}
    out["kmsKeyArn"] = value["kms_key_arn"]
    out["s3BucketArn"] = value["s3_bucket_arn"]
    out["s3BucketOwner"] = value["s3_bucket_owner"]
    return out


def _deserialize_json(data: dict) -> DataRetentionStorageConfiguration:
    out: DataRetentionStorageConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    else:
        out["kms_key_arn"] = ""
    if data.get("s3BucketArn") is not None:
        out["s3_bucket_arn"] = data["s3BucketArn"]
    else:
        out["s3_bucket_arn"] = ""
    if data.get("s3BucketOwner") is not None:
        out["s3_bucket_owner"] = data["s3BucketOwner"]
    else:
        out["s3_bucket_owner"] = ""
    return out
