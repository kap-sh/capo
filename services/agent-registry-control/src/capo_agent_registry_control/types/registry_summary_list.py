"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RegistrySummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_agent_registry_control.types.registry_summary

RegistrySummaryList: TypeAlias = list[
    "capo_agent_registry_control.types.registry_summary.RegistrySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RegistrySummaryList:
    import capo_agent_registry_control.types.registry_summary

    out: RegistrySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_agent_registry_control.types.registry_summary._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RegistrySummaryList) -> list[Any]:
    import capo_agent_registry_control.types.registry_summary

    return [
        capo_agent_registry_control.types.registry_summary._redact_sensitive(item)
        for item in value
    ]
