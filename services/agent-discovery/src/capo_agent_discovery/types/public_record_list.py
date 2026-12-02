"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#PublicRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_agent_discovery.types.public_record

PublicRecordList: TypeAlias = list[
    "capo_agent_discovery.types.public_record.PublicRecord"
]


# --- restJson1 ser/de ---
def serialize_json(value: PublicRecordList) -> list:
    import capo_agent_discovery.types.public_record

    out: list = []
    for item in value:
        out.append(capo_agent_discovery.types.public_record.serialize_json(item))
    return out


def deserialize_json(data: list) -> PublicRecordList:
    import capo_agent_discovery.types.public_record

    out: PublicRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_agent_discovery.types.public_record.deserialize_json(item))
    return out
