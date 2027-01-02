"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationDefinitionSummariesList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_definition_summary

NetworkMigrationDefinitionSummariesList: TypeAlias = list[
    "capo_mgn.types.network_migration_definition_summary.NetworkMigrationDefinitionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkMigrationDefinitionSummariesList:
    import capo_mgn.types.network_migration_definition_summary

    out: NetworkMigrationDefinitionSummariesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.network_migration_definition_summary._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: NetworkMigrationDefinitionSummariesList) -> list[Any]:
    import capo_mgn.types.network_migration_definition_summary

    return [
        capo_mgn.types.network_migration_definition_summary._redact_sensitive(item)
        for item in value
    ]
