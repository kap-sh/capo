"""Generated from Smithy shape ``com.amazonaws.connect#AgentContactReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.agent_contact_reference

AgentContactReferenceList: TypeAlias = list[
    "capo_connect.types.agent_contact_reference.AgentContactReference"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AgentContactReferenceList:
    import capo_connect.types.agent_contact_reference

    out: AgentContactReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.agent_contact_reference.deserialize_json(item))
    return out
