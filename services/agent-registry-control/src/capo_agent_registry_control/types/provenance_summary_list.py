"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#ProvenanceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_agent_registry_control.types.provenance_summary

ProvenanceSummaryList: TypeAlias = list[
    "capo_agent_registry_control.types.provenance_summary.ProvenanceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProvenanceSummaryList:
    import capo_agent_registry_control.types.provenance_summary

    out: ProvenanceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_agent_registry_control.types.provenance_summary._deserialize_json(item)
        )
    return out
