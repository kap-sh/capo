"""Generated from Smithy shape ``com.amazonaws.ssoadmin#EncryptionConfigurationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.kms_key_arn
    import capo_sso_admin.types.kms_key_status
    import capo_sso_admin.types.kms_key_type
    import capo_sso_admin.types.reason


class EncryptionConfigurationDetails(TypedDict, closed=True):
    key_type: NotRequired["capo_sso_admin.types.kms_key_type.KmsKeyType"]
    """<p>The type of KMS key used for encryption.</p>"""
    kms_key_arn: NotRequired["capo_sso_admin.types.kms_key_arn.KmsKeyArn"]
    """<p>The ARN of the KMS key currently used to encrypt data in your IAM Identity Center instance. </p>"""
    encryption_status: NotRequired["capo_sso_admin.types.kms_key_status.KmsKeyStatus"]
    """<p>The current status of encryption configuration.</p>"""
    encryption_status_reason: NotRequired["capo_sso_admin.types.reason.Reason"]
    """<p>Provides additional context about the current encryption status. This field is particularly useful when the encryption status is UPDATE_FAILED. When encryption configuration update fails, this field contains information about the cause, which may include KMS key access issues, key not found errors, invalid key configuration, key in an invalid state, or a disabled key. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EncryptionConfigurationDetails:
    out: EncryptionConfigurationDetails = {}  # type: ignore[typeddict-item]
    if data.get("KeyType") is not None:
        import capo_sso_admin.types.kms_key_type

        out["key_type"] = capo_sso_admin.types.kms_key_type._deserialize_aws_json_1_1(
            data["KeyType"]
        )
    if data.get("KmsKeyArn") is not None:
        out["kms_key_arn"] = data["KmsKeyArn"]
    if data.get("EncryptionStatus") is not None:
        import capo_sso_admin.types.kms_key_status

        out["encryption_status"] = (
            capo_sso_admin.types.kms_key_status._deserialize_aws_json_1_1(
                data["EncryptionStatus"]
            )
        )
    if data.get("EncryptionStatusReason") is not None:
        out["encryption_status_reason"] = data["EncryptionStatusReason"]
    return out
