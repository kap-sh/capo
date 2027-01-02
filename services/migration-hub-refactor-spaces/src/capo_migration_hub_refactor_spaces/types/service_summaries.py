"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#ServiceSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.service_summary

ServiceSummaries: TypeAlias = list[
    "capo_migration_hub_refactor_spaces.types.service_summary.ServiceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceSummaries:
    import capo_migration_hub_refactor_spaces.types.service_summary

    out: ServiceSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migration_hub_refactor_spaces.types.service_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: ServiceSummaries) -> list[Any]:
    import capo_migration_hub_refactor_spaces.types.service_summary

    return [
        capo_migration_hub_refactor_spaces.types.service_summary._redact_sensitive(item)
        for item in value
    ]
