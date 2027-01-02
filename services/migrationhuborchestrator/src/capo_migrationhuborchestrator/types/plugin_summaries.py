"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#PluginSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.plugin_summary

PluginSummaries: TypeAlias = list[
    "capo_migrationhuborchestrator.types.plugin_summary.PluginSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PluginSummaries:
    import capo_migrationhuborchestrator.types.plugin_summary

    out: PluginSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhuborchestrator.types.plugin_summary._deserialize_json(item)
        )
    return out
