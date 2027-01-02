"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#AccountQuotaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.account_quota

AccountQuotaList: TypeAlias = list[
    "capo_database_migration_service.types.account_quota.AccountQuota"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AccountQuotaList:
    import capo_database_migration_service.types.account_quota

    out: AccountQuotaList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.account_quota._deserialize_aws_json_1_1(
                item
            )
        )
    return out
