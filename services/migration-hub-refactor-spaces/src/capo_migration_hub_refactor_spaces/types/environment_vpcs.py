"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#EnvironmentVpcs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.environment_vpc

EnvironmentVpcs: TypeAlias = list[
    "capo_migration_hub_refactor_spaces.types.environment_vpc.EnvironmentVpc"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnvironmentVpcs:
    import capo_migration_hub_refactor_spaces.types.environment_vpc

    out: EnvironmentVpcs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migration_hub_refactor_spaces.types.environment_vpc._deserialize_json(
                item
            )
        )
    return out
