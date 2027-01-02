"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#PublicRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_agent_discovery.types.public_record

PublicRecordList: TypeAlias = list[
    "capo_agent_discovery.types.public_record.PublicRecord"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PublicRecordList:
    import capo_agent_discovery.types.public_record

    out: PublicRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_agent_discovery.types.public_record._deserialize_json(item))
    return out
