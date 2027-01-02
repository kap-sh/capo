"""Generated from Smithy shape ``com.amazonaws.secretsmanager#SecretListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_secrets_manager.types.secret_list_entry

SecretListType: TypeAlias = list[
    "capo_secrets_manager.types.secret_list_entry.SecretListEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SecretListType:
    import capo_secrets_manager.types.secret_list_entry

    out: SecretListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_secrets_manager.types.secret_list_entry._deserialize_aws_json_1_1(item)
        )
    return out
