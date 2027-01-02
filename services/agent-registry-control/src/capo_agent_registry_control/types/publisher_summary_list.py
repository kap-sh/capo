"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#PublisherSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_agent_registry_control.types.publisher_summary

PublisherSummaryList: TypeAlias = list[
    "capo_agent_registry_control.types.publisher_summary.PublisherSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PublisherSummaryList:
    import capo_agent_registry_control.types.publisher_summary

    out: PublisherSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_agent_registry_control.types.publisher_summary._deserialize_json(item)
        )
    return out
