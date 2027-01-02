"""Generated from Smithy shape ``com.amazonaws.glue#S3Encryption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.kms_key_arn
    import capo_glue.types.s3_encryption_mode


class S3Encryption(TypedDict, closed=True):
    s3_encryption_mode: NotRequired[
        "capo_glue.types.s3_encryption_mode.S3EncryptionMode"
    ]
    """<p>The encryption mode to use for Amazon S3 data.</p>"""
    kms_key_arn: NotRequired["capo_glue.types.kms_key_arn.KmsKeyArn"]
    """<p>The Amazon Resource Name (ARN) of the KMS key to be used to encrypt the data.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3Encryption) -> dict:
    out: dict = {}
    if "s3_encryption_mode" in value:
        import capo_glue.types.s3_encryption_mode

        out["S3EncryptionMode"] = (
            capo_glue.types.s3_encryption_mode._serialize_aws_json_1_1(
                value["s3_encryption_mode"]
            )
        )
    if "kms_key_arn" in value:
        out["KmsKeyArn"] = value["kms_key_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> S3Encryption:
    out: S3Encryption = {}  # type: ignore[typeddict-item]
    if data.get("S3EncryptionMode") is not None:
        import capo_glue.types.s3_encryption_mode

        out["s3_encryption_mode"] = (
            capo_glue.types.s3_encryption_mode._deserialize_aws_json_1_1(
                data["S3EncryptionMode"]
            )
        )
    if data.get("KmsKeyArn") is not None:
        out["kms_key_arn"] = data["KmsKeyArn"]
    return out
