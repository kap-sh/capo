"""Generated from Smithy shape ``com.amazonaws.ssoadmin#DelegatedAdministratorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.account_id

DelegatedAdministratorList: TypeAlias = list[
    "capo_sso_admin.types.account_id.AccountId"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DelegatedAdministratorList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> DelegatedAdministratorList:
    return [item for item in data if item is not None]
