"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#LimitationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.limitation

LimitationList: TypeAlias = list[
    "capo_database_migration_service.types.limitation.Limitation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LimitationList:
    import capo_database_migration_service.types.limitation

    out: LimitationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.limitation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
