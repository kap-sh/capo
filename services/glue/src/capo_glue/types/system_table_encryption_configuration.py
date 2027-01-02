"""Generated from Smithy shape ``com.amazonaws.glue#SystemTableEncryptionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.arn_string
    import capo_glue.types.generic_string


class SystemTableEncryptionConfiguration(TypedDict, closed=True):
    encryption_type: "capo_glue.types.generic_string.GenericString"
    """<p>The type of encryption to use for the system table. Valid values are <code>SSE_S3</code> and <code>SSE_KMS</code>.</p>"""
    kms_key_arn: NotRequired["capo_glue.types.arn_string.ArnString"]
    """<p>The Amazon Resource Name (ARN) of the KMS key used to encrypt the system table. This field is required when <code>EncryptionType</code> is <code>SSE_KMS</code>, and must not be specified when <code>EncryptionType</code> is <code>SSE_S3</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SystemTableEncryptionConfiguration) -> dict:
    out: dict = {}
    out["EncryptionType"] = value["encryption_type"]
    if "kms_key_arn" in value:
        out["KmsKeyArn"] = value["kms_key_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SystemTableEncryptionConfiguration:
    out: SystemTableEncryptionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EncryptionType") is not None:
        out["encryption_type"] = data["EncryptionType"]
    else:
        out["encryption_type"] = ""
    if data.get("KmsKeyArn") is not None:
        out["kms_key_arn"] = data["KmsKeyArn"]
    return out
