"""Generated from Smithy shape ``com.amazonaws.organizations#CreateAccountStatuses``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_organizations.types.create_account_status

CreateAccountStatuses: TypeAlias = list[
    "capo_organizations.types.create_account_status.CreateAccountStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CreateAccountStatuses:
    import capo_organizations.types.create_account_status

    out: CreateAccountStatuses = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_organizations.types.create_account_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out


def _redact_sensitive(value: CreateAccountStatuses) -> list[Any]:
    import capo_organizations.types.create_account_status

    return [
        capo_organizations.types.create_account_status._redact_sensitive(item)
        for item in value
    ]
