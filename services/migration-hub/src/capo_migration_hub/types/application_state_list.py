"""Generated from Smithy shape ``com.amazonaws.migrationhub#ApplicationStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migration_hub.types.application_state

ApplicationStateList: TypeAlias = list[
    "capo_migration_hub.types.application_state.ApplicationState"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApplicationStateList:
    import capo_migration_hub.types.application_state

    out: ApplicationStateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migration_hub.types.application_state._deserialize_aws_json_1_1(item)
        )
    return out
