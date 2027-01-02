"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#S3Configuration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.s3_bucket_name
    import capo_timestream_write.types.s3_encryption_option
    import capo_timestream_write.types.s3_object_key_prefix
    import capo_timestream_write.types.string_value2048


class S3Configuration(TypedDict, closed=True):
    bucket_name: NotRequired["capo_timestream_write.types.s3_bucket_name.S3BucketName"]
    """<p>The bucket name of the customer S3 bucket.</p>"""
    object_key_prefix: NotRequired[
        "capo_timestream_write.types.s3_object_key_prefix.S3ObjectKeyPrefix"
    ]
    """<p>The object key preview for the customer S3 location.</p>"""
    encryption_option: NotRequired[
        "capo_timestream_write.types.s3_encryption_option.S3EncryptionOption"
    ]
    """<p>The encryption option for the customer S3 location. Options are S3 server-side encryption with an S3 managed key or Amazon Web Services managed key.</p>"""
    kms_key_id: NotRequired[
        "capo_timestream_write.types.string_value2048.StringValue2048"
    ]
    """<p>The KMS key ID for the customer S3 location when encrypting with an Amazon Web Services managed key.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: S3Configuration) -> dict:
    out: dict = {}
    if "bucket_name" in value:
        out["BucketName"] = value["bucket_name"]
    if "object_key_prefix" in value:
        out["ObjectKeyPrefix"] = value["object_key_prefix"]
    if "encryption_option" in value:
        import capo_timestream_write.types.s3_encryption_option

        out["EncryptionOption"] = (
            capo_timestream_write.types.s3_encryption_option._serialize_aws_json_1_0(
                value["encryption_option"]
            )
        )
    if "kms_key_id" in value:
        out["KmsKeyId"] = value["kms_key_id"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> S3Configuration:
    out: S3Configuration = {}  # type: ignore[typeddict-item]
    if data.get("BucketName") is not None:
        out["bucket_name"] = data["BucketName"]
    if data.get("ObjectKeyPrefix") is not None:
        out["object_key_prefix"] = data["ObjectKeyPrefix"]
    if data.get("EncryptionOption") is not None:
        import capo_timestream_write.types.s3_encryption_option

        out["encryption_option"] = (
            capo_timestream_write.types.s3_encryption_option._deserialize_aws_json_1_0(
                data["EncryptionOption"]
            )
        )
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    return out
