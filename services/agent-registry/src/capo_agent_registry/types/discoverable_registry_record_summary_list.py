"""Generated from Smithy shape ``com.amazonaws.agentregistry#DiscoverableRegistryRecordSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_agent_registry.types.discoverable_registry_record_summary

DiscoverableRegistryRecordSummaryList: TypeAlias = list[
    "capo_agent_registry.types.discoverable_registry_record_summary.DiscoverableRegistryRecordSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DiscoverableRegistryRecordSummaryList:
    import capo_agent_registry.types.discoverable_registry_record_summary

    out: DiscoverableRegistryRecordSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_agent_registry.types.discoverable_registry_record_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: DiscoverableRegistryRecordSummaryList) -> list[Any]:
    import capo_agent_registry.types.discoverable_registry_record_summary

    return [
        capo_agent_registry.types.discoverable_registry_record_summary._redact_sensitive(
            item
        )
        for item in value
    ]
