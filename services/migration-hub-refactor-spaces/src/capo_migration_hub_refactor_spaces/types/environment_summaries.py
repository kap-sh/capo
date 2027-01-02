"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#EnvironmentSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.environment_summary

EnvironmentSummaries: TypeAlias = list[
    "capo_migration_hub_refactor_spaces.types.environment_summary.EnvironmentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnvironmentSummaries:
    import capo_migration_hub_refactor_spaces.types.environment_summary

    out: EnvironmentSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migration_hub_refactor_spaces.types.environment_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: EnvironmentSummaries) -> list[Any]:
    import capo_migration_hub_refactor_spaces.types.environment_summary

    return [
        capo_migration_hub_refactor_spaces.types.environment_summary._redact_sensitive(
            item
        )
        for item in value
    ]
