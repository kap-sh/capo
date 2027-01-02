"""Generated from Smithy shape ``com.amazonaws.secretsmanager#KmsKeyIdListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_secrets_manager.types.kms_key_id_type

KmsKeyIdListType: TypeAlias = list[
    "capo_secrets_manager.types.kms_key_id_type.KmsKeyIdType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> KmsKeyIdListType:
    return [item for item in data if item is not None]
