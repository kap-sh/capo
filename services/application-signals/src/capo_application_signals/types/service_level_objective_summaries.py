"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ServiceLevelObjectiveSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.service_level_objective_summary

ServiceLevelObjectiveSummaries: TypeAlias = list[
    "capo_application_signals.types.service_level_objective_summary.ServiceLevelObjectiveSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceLevelObjectiveSummaries:
    import capo_application_signals.types.service_level_objective_summary

    out: ServiceLevelObjectiveSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_signals.types.service_level_objective_summary._deserialize_json(
                item
            )
        )
    return out
