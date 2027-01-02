"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#DescriptorMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_agent_discovery.types.descriptor_entry
    import capo_agent_discovery.types.descriptor_slot_key

DescriptorMap: TypeAlias = dict[
    "capo_agent_discovery.types.descriptor_slot_key.descriptorSlotKey",
    "capo_agent_discovery.types.descriptor_entry.DescriptorEntry",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescriptorMap:
    out: DescriptorMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_agent_discovery.types.descriptor_entry

        out[key] = capo_agent_discovery.types.descriptor_entry._deserialize_json(value)
    return out
