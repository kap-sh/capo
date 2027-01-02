"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#InstanceProfileList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.instance_profile

InstanceProfileList: TypeAlias = list[
    "capo_database_migration_service.types.instance_profile.InstanceProfile"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceProfileList:
    import capo_database_migration_service.types.instance_profile

    out: InstanceProfileList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.instance_profile._deserialize_aws_json_1_1(
                item
            )
        )
    return out
