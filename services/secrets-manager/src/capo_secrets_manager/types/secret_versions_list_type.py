"""Generated from Smithy shape ``com.amazonaws.secretsmanager#SecretVersionsListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_secrets_manager.types.secret_versions_list_entry

SecretVersionsListType: TypeAlias = list[
    "capo_secrets_manager.types.secret_versions_list_entry.SecretVersionsListEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SecretVersionsListType:
    import capo_secrets_manager.types.secret_versions_list_entry

    out: SecretVersionsListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_secrets_manager.types.secret_versions_list_entry._deserialize_aws_json_1_1(
                item
            )
        )
    return out
