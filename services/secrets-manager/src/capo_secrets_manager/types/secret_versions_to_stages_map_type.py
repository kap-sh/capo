"""Generated from Smithy shape ``com.amazonaws.secretsmanager#SecretVersionsToStagesMapType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_secrets_manager.types.secret_version_id_type
    import capo_secrets_manager.types.secret_version_stages_type

SecretVersionsToStagesMapType: TypeAlias = dict[
    "capo_secrets_manager.types.secret_version_id_type.SecretVersionIdType",
    "capo_secrets_manager.types.secret_version_stages_type.SecretVersionStagesType",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SecretVersionsToStagesMapType:
    out: SecretVersionsToStagesMapType = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_secrets_manager.types.secret_version_stages_type

        out[key] = (
            capo_secrets_manager.types.secret_version_stages_type._deserialize_aws_json_1_1(
                value
            )
        )
    return out
