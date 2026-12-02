"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#ProvenanceLinkList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_agent_discovery.types.provenance_link

ProvenanceLinkList: TypeAlias = list[
    "capo_agent_discovery.types.provenance_link.ProvenanceLink"
]


# --- restJson1 ser/de ---
def serialize_json(value: ProvenanceLinkList) -> list:
    import capo_agent_discovery.types.provenance_link

    out: list = []
    for item in value:
        out.append(capo_agent_discovery.types.provenance_link.serialize_json(item))
    return out


def deserialize_json(data: list) -> ProvenanceLinkList:
    import capo_agent_discovery.types.provenance_link

    out: ProvenanceLinkList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_agent_discovery.types.provenance_link.deserialize_json(item))
    return out
