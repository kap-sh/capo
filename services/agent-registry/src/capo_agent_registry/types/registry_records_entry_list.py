"""Generated from Smithy shape ``com.amazonaws.agentregistry#RegistryRecordsEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_agent_registry.types.registry_records_entry

RegistryRecordsEntryList: TypeAlias = list[
    "capo_agent_registry.types.registry_records_entry.RegistryRecordsEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryRecordsEntryList) -> list:
    import capo_agent_registry.types.registry_records_entry

    out: list = []
    for item in value:
        out.append(
            capo_agent_registry.types.registry_records_entry._serialize_json(item)
        )
    return out
