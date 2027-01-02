"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ServiceLevelObjectiveBudgetReports``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.service_level_objective_budget_report

ServiceLevelObjectiveBudgetReports: TypeAlias = list[
    "capo_application_signals.types.service_level_objective_budget_report.ServiceLevelObjectiveBudgetReport"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceLevelObjectiveBudgetReports:
    import capo_application_signals.types.service_level_objective_budget_report

    out: ServiceLevelObjectiveBudgetReports = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_signals.types.service_level_objective_budget_report._deserialize_json(
                item
            )
        )
    return out
