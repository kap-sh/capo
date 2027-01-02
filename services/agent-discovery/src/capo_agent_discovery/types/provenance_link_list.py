"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#ProvenanceLinkList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_agent_discovery.types.provenance_link

ProvenanceLinkList: TypeAlias = list[
    "capo_agent_discovery.types.provenance_link.ProvenanceLink"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProvenanceLinkList:
    import capo_agent_discovery.types.provenance_link

    out: ProvenanceLinkList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_agent_discovery.types.provenance_link._deserialize_json(item))
    return out
