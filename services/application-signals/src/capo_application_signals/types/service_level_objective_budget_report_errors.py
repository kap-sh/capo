"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ServiceLevelObjectiveBudgetReportErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.service_level_objective_budget_report_error

ServiceLevelObjectiveBudgetReportErrors: TypeAlias = list[
    "capo_application_signals.types.service_level_objective_budget_report_error.ServiceLevelObjectiveBudgetReportError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceLevelObjectiveBudgetReportErrors:
    import capo_application_signals.types.service_level_objective_budget_report_error

    out: ServiceLevelObjectiveBudgetReportErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_signals.types.service_level_objective_budget_report_error._deserialize_json(
                item
            )
        )
    return out
