"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomationruntime#EncryptionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation_runtime.types.encryption_context_map
    import capo_bedrock_data_automation_runtime.types.kms_key_id


class EncryptionConfiguration(TypedDict, closed=True):
    kms_key_id: "capo_bedrock_data_automation_runtime.types.kms_key_id.KMSKeyId"
    """Customer KMS key used for encryption"""
    kms_encryption_context: NotRequired[
        "capo_bedrock_data_automation_runtime.types.encryption_context_map.EncryptionContextMap"
    ]
    """KMS encryption context."""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EncryptionConfiguration) -> dict:
    out: dict = {}
    out["kmsKeyId"] = value["kms_key_id"]
    if "kms_encryption_context" in value:
        import capo_bedrock_data_automation_runtime.types.encryption_context_map

        out["kmsEncryptionContext"] = (
            capo_bedrock_data_automation_runtime.types.encryption_context_map._serialize_aws_json_1_1(
                value["kms_encryption_context"]
            )
        )
    return out
