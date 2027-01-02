"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#ApplicationSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.application_summary

ApplicationSummaries: TypeAlias = list[
    "capo_migration_hub_refactor_spaces.types.application_summary.ApplicationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApplicationSummaries:
    import capo_migration_hub_refactor_spaces.types.application_summary

    out: ApplicationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migration_hub_refactor_spaces.types.application_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: ApplicationSummaries) -> list[Any]:
    import capo_migration_hub_refactor_spaces.types.application_summary

    return [
        capo_migration_hub_refactor_spaces.types.application_summary._redact_sensitive(
            item
        )
        for item in value
    ]
